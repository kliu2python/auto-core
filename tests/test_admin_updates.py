import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.database import Base, get_db, User, Group
from main import app
from jose import jwt
from app.core.config import SECRET_KEY, ALGORITHM

# Setup test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    # Create admin user
    admin = User(username="admin", role="admin", hashed_password="hashed_password")
    db.add(admin)
    # Create regular user
    user = User(username="user1", role="user", hashed_password="hashed_password")
    db.add(user)
    # Create group
    group = Group(name="Group1")
    db.add(group)
    db.commit()
    yield
    Base.metadata.drop_all(bind=engine)

def get_admin_token():
    return jwt.encode({"sub": "admin"}, SECRET_KEY, algorithm=ALGORITHM)

def test_admin_get_users_pagination():
    token = get_admin_token()
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/admin/users?page=1&page_size=1", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "items" in data
    assert len(data["items"]) == 1

def test_admin_delete_user():
    token = get_admin_token()
    headers = {"Authorization": f"Bearer {token}"}
    
    # Get user id
    db = TestingSessionLocal()
    user = db.query(User).filter(User.username == "user1").first()
    user_id = user.id
    db.close()
    
    response = client.delete(f"/admin/users/{user_id}", headers=headers)
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    
    # Verify user is deleted
    db = TestingSessionLocal()
    user = db.query(User).filter(User.id == user_id).first()
    assert user is None
    db.close()

def test_admin_delete_self_fails():
    token = get_admin_token()
    headers = {"Authorization": f"Bearer {token}"}
    
    # Get admin id
    db = TestingSessionLocal()
    admin = db.query(User).filter(User.username == "admin").first()
    admin_id = admin.id
    db.close()
    
    response = client.delete(f"/admin/users/{admin_id}", headers=headers)
    assert response.status_code == 400
    assert "Cannot delete yourself" in response.json()["detail"]

def test_admin_get_groups_pagination():
    token = get_admin_token()
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/admin/groups/detail?page=1&page_size=1", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "items" in data
    assert len(data["items"]) == 1

def test_admin_get_tools_pagination():
    token = get_admin_token()
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/admin/tools?page=1&page_size=2", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "items" in data
    assert len(data["items"]) == 2

def test_admin_reset_password():
    token = get_admin_token()
    headers = {"Authorization": f"Bearer {token}"}
    
    # Get user id
    db = TestingSessionLocal()
    user = db.query(User).filter(User.username == "user1").first()
    user_id = user.id
    db.close()
    
    response = client.post(f"/admin/users/{user_id}/reset-password", headers=headers, json={"new_p": "new_secret_password"})
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    
    # Verify password was updated
    from app.core.auth import verify_password
    db = TestingSessionLocal()
    user = db.query(User).filter(User.id == user_id).first()
    assert verify_password("new_secret_password", user.hashed_password)
    db.close()

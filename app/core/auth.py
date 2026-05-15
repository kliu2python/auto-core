from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from app.core.config import SECRET_KEY, ALGORITHM, redis_client, ACCESS_TOKEN_EXPIRE_MINUTES
from app.core.database import User

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# --- SQLite Operations ---
def save_user(db: Session, username, password_hash, role="user", group_id=None):
    db_user = User(
        username=username, 
        hashed_password=password_hash, 
        role=role
    )
    # Note: Many-to-many groups are handled in the route normally, 
    # but we keep this signature simple for basic user creation.
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user(db: Session, username):
    return db.query(User).filter(User.username == username).first()

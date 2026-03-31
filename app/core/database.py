from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, ForeignKey, Table, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent.parent
DB_URL = f"sqlite:///{BASE_DIR}/factory.db"

engine = create_engine(DB_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

user_groups = Table(
    "user_groups",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("group_id", Integer, ForeignKey("groups.id"), primary_key=True)
)

class Group(Base):
    __tablename__ = "groups"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    users = relationship("User", secondary=user_groups, back_populates="groups")
    tasks = relationship("Task", back_populates="group")

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String, default="user")
    created_at = Column(DateTime, default=datetime.utcnow)
    groups = relationship("Group", secondary=user_groups, back_populates="users")
    tasks = relationship("Task", back_populates="creator")

class Task(Base):
    __tablename__ = "tasks"
    id = Column(String, primary_key=True) # task_xxxx
    url = Column(String)
    goal = Column(Text)
    status = Column(String, default="pending") # pending, planning, running, completed, failed
    plan = Column(Text, nullable=True) # JSON string of steps
    is_public = Column(Boolean, default=False)
    generation_mode = Column(String, default="fuzzy") # fuzzy or precise
    created_at = Column(DateTime, default=datetime.utcnow)
    
    creator_id = Column(Integer, ForeignKey("users.id"))
    group_id = Column(Integer, ForeignKey("groups.id"))
    
    creator = relationship("User", back_populates="tasks")
    group = relationship("Group", back_populates="tasks")

def init_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    if not db.query(Group).filter(Group.name == "Global").first():
        db.add(Group(name="Global"))
        db.commit()
    db.close()

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, ForeignKey, Table, Text, LargeBinary, inspect, text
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
    credentials = relationship("Credential", back_populates="group")

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String, default="user")
    created_at = Column(DateTime, default=datetime.utcnow)
    onboarding_dismissed = Column(Boolean, default=False)  # Track if onboarding was dismissed
    groups = relationship("Group", secondary=user_groups, back_populates="users")
    tasks = relationship("Task", back_populates="creator")

class Credential(Base):
    __tablename__ = "credentials"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True) # e.g., "FortiGate Prod"
    username = Column(String)
    password = Column(String) 
    email_user = Column(String, nullable=True) # Optional for OTP
    email_pass = Column(String, nullable=True) # Optional for OTP
    pop3_server = Column(String, nullable=True, default="pop.gmail.com")
    group_id = Column(Integer, ForeignKey("groups.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    group = relationship("Group", back_populates="credentials")

class Task(Base):
    __tablename__ = "tasks"
    id = Column(String, primary_key=True) # task_xxxx
    mission = Column(Text)  # New field: Mission subject
    url = Column(String)
    goal = Column(Text)
    status = Column(String, default="pending") # pending, planning, ready, running, recovering, completed, achieved, failed, stopped
    plan = Column(Text, nullable=True) # JSON string of steps
    video_url = Column(String, nullable=True)
    report_url = Column(String, nullable=True)
    is_public = Column(Boolean, default=False)
    share_token = Column(String, unique=True, index=True, nullable=True)
    share_created_at = Column(DateTime, nullable=True)
    enable_uiux = Column(Boolean, default=True)
    platform = Column(String, default="web") # web, android_emulator, android_real, ios_real
    platform_config = Column(Text, nullable=True) # JSON string with device/app details
    language = Column(String, default="English")
    generation_mode = Column(String, default="fuzzy") # fuzzy or precise
    failure_reason = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    started_at = Column(DateTime, nullable=True)
    finished_at = Column(DateTime, nullable=True)

    # Timeout tracking
    heartbeat_at = Column(DateTime, nullable=True)  # Last activity timestamp
    timeout_seconds = Column(Integer, default=1800)  # Default 30min timeout
    
    creator_id = Column(Integer, ForeignKey("users.id"))
    group_id = Column(Integer, ForeignKey("groups.id"))
    credential_id = Column(Integer, ForeignKey("credentials.id"), nullable=True)
    config_map_id = Column(Integer, ForeignKey("config_maps.id"), nullable=True)
    case_id = Column(String, ForeignKey("composed_test_cases.id"), nullable=True)
    external_id = Column(String, nullable=True) # Optional external executor reference
    
    creator = relationship("User", back_populates="tasks")
    group = relationship("Group", back_populates="tasks")
    credential = relationship("Credential")
    config_map = relationship("ConfigMap")
    case = relationship("ComposedTestCase")

class TaskExecutionState(Base):
    __tablename__ = "task_execution_states"
    task_id = Column(String, ForeignKey("tasks.id"), primary_key=True)
    current_step_index = Column(Integer, default=0)
    current_action_index = Column(Integer, default=0)
    completed_steps = Column(Text, default="[]")
    history = Column(Text, default="[]")
    last_snapshot_path = Column(String, nullable=True)
    last_error = Column(Text, nullable=True)
    failure_category = Column(String, nullable=True)
    recovery_attempts = Column(Integer, default=0)
    max_recovery_attempts = Column(Integer, default=5)
    heartbeat_at = Column(DateTime, nullable=True)
    last_checkpoint_at = Column(DateTime, nullable=True)
    recovery_started_at = Column(DateTime, nullable=True)
    recovery_finished_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    task = relationship("Task")

class Issue(Base):
    __tablename__ = "issues"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(Text)
    status = Column(String, default="new") # new, assigned, denied, completed
    issue_type = Column(String, default="bug") # bug, feature, question
    priority = Column(String, default="medium") # low, medium, high, critical
    fix_schedule = Column(String, nullable=True) # e.g. "v1.1", "2026-Q2"
    created_at = Column(DateTime, default=datetime.utcnow)
    finished_at = Column(DateTime, nullable=True)
    
    creator_id = Column(Integer, ForeignKey("users.id"))
    creator = relationship("User")
    replies = relationship("IssueReply", back_populates="issue", cascade="all, delete-orphan")
    attachments = relationship("Attachment", back_populates="issue", cascade="all, delete-orphan")

class Attachment(Base):
    __tablename__ = "attachments"
    id = Column(Integer, primary_key=True, index=True)
    issue_id = Column(Integer, ForeignKey("issues.id"))
    filename = Column(String)
    content_type = Column(String)
    data = Column(LargeBinary)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    issue = relationship("Issue", back_populates="attachments")

class IssueReply(Base):
    __tablename__ = "issue_replies"
    id = Column(Integer, primary_key=True, index=True)
    issue_id = Column(Integer, ForeignKey("issues.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    content = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    issue = relationship("Issue", back_populates="replies")
    user = relationship("User")

class ScriptRun(Base):
    __tablename__ = "script_runs"
    id = Column(Integer, primary_key=True, index=True)
    script_id = Column(String, index=True)
    script_name = Column(String, nullable=True)
    status = Column(String, default="running") # running, completed, failed
    report_url = Column(String, nullable=True)
    logs = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    finished_at = Column(DateTime, nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User")

class TestCaseRun(Base):
    __tablename__ = "test_case_runs"
    id = Column(String, primary_key=True) # run_xxxx
    case_id = Column(String, ForeignKey("composed_test_cases.id"))
    url = Column(String)
    status = Column(String, default="pending") # pending, running, completed, failed
    report_url = Column(String, nullable=True)
    failure_reason = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    started_at = Column(DateTime, nullable=True)
    finished_at = Column(DateTime, nullable=True)
    
    creator_id = Column(Integer, ForeignKey("users.id"))
    group_id = Column(Integer, ForeignKey("groups.id"))
    credential_id = Column(Integer, ForeignKey("credentials.id"), nullable=True)
    platform_config = Column(Text, nullable=True)
    
    creator = relationship("User")
    group = relationship("Group")
    case = relationship("ComposedTestCase")
    credential = relationship("Credential")

class MetaTestCase(Base):
    __tablename__ = "meta_test_cases"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    type = Column(String) # e.g., "login", "navigation", "action"
    tags = Column(String) # comma-separated
    prereq = Column(String, nullable=True)
    group_id = Column(Integer, ForeignKey("groups.id"))
    steps_json = Column(Text) # The core logic of this lego block
    created_at = Column(DateTime, default=datetime.utcnow)

    group = relationship("Group")

class ComposedTestCase(Base):
    __tablename__ = "composed_test_cases"
    id = Column(String, primary_key=True) # case_xxxx
    name = Column(String, index=True)
    url = Column(String)
    goal = Column(Text)
    tags = Column(String, nullable=True)
    enable_uiux = Column(Boolean, default=True)
    platform = Column(String, default="web") # web, android_emulator, android_real, ios_real
    platform_config = Column(Text, nullable=True)
    is_disabled = Column(Boolean, default=False)
    language = Column(String, default="English")
    steps_json = Column(Text) # Ordered list of lego block references and overrides
    creator_id = Column(Integer, ForeignKey("users.id"))
    group_id = Column(Integer, ForeignKey("groups.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

    creator = relationship("User")
    group = relationship("Group")
    history = relationship("TestCaseHistory", back_populates="case", cascade="all, delete-orphan")

class BatchTestTarget(Base):
    __tablename__ = "batch_test_targets"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(Text)
    source_type = Column(String, default="manual")
    steps_json = Column(Text, nullable=True)
    domain_context_json = Column(Text, nullable=True)
    status = Column(String, default="New") # New, Pending, Approved, Denied
    failure_reason = Column(Text, nullable=True)
    reviewer_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    creator_id = Column(Integer, ForeignKey("users.id"))
    group_id = Column(Integer, ForeignKey("groups.id"))
    case_id = Column(String, ForeignKey("composed_test_cases.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    reviewer = relationship("User", foreign_keys=[reviewer_id])
    creator = relationship("User", foreign_keys=[creator_id])
    group = relationship("Group")
    case = relationship("ComposedTestCase")

class TestCaseHistory(Base):
    __tablename__ = "test_case_history"
    id = Column(Integer, primary_key=True)
    case_id = Column(String, ForeignKey("composed_test_cases.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    change_summary = Column(Text) # e.g. "Updated goal and added 2 steps"
    created_at = Column(DateTime, default=datetime.utcnow)

    case = relationship("ComposedTestCase", back_populates="history")
    user = relationship("User")
class ConfigMap(Base):
    __tablename__ = "config_maps"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    filename = Column(String)
    content_type = Column(String)
    data = Column(LargeBinary) # Store file content directly
    group_id = Column(Integer, ForeignKey("groups.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

    group = relationship("Group")

class MobileApp(Base):
    __tablename__ = "mobile_apps"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    package_id = Column(String, index=True) # com.fortinet.ftm or bundle id
    platform = Column(String) # android, ios
    created_at = Column(DateTime, default=datetime.utcnow)

class MobileResourceLock(Base):
    __tablename__ = "mobile_resource_locks"
    id = Column(Integer, primary_key=True, index=True)
    resource_id = Column(String, index=True) # udid or pod_name
    task_id = Column(String, index=True, nullable=True) # task_xxxx
    run_id = Column(String, index=True, nullable=True)  # run_xxxx
    user_id = Column(Integer, ForeignKey("users.id"))
    locked_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User")

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(String, index=True, nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    level = Column(String) # INFO, ERROR, WARNING
    module = Column(String) # Planner, Thinker, Worker, API
    message = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User")

def init_db():
    Base.metadata.create_all(bind=engine)
    _run_schema_bootstrap()
    db = SessionLocal()
    global_group = db.query(Group).filter(Group.name == "Global").first()
    if not global_group:
        global_group = Group(name="Global")
        db.add(global_group)
        db.commit()
        db.refresh(global_group)
    
    # Auto-enroll admin to Global group
    admin = db.query(User).filter(User.role == "admin").first()
    if admin and global_group not in admin.groups:
        admin.groups.append(global_group)
        db.commit()
    
    db.close()

def _run_schema_bootstrap():
    """Apply guarded SQLite schema updates that create_all() cannot perform."""
    inspector = inspect(engine)
    if "tasks" not in inspector.get_table_names():
        return

    task_existing = {col["name"] for col in inspector.get_columns("tasks")}
    task_guarded_columns = {
        "heartbeat_at": "DATETIME",
        "timeout_seconds": "INTEGER DEFAULT 1800",
        "external_id": "VARCHAR",
        "language": "VARCHAR DEFAULT 'English'",
        "share_token": "VARCHAR",
        "share_created_at": "DATETIME",
    }
    with engine.begin() as conn:
        for column_name, ddl in task_guarded_columns.items():
            if column_name not in task_existing:
                conn.execute(text(f"ALTER TABLE tasks ADD COLUMN {column_name} {ddl}"))

        if "credentials" in inspector.get_table_names():
            credential_existing = {col["name"] for col in inspector.get_columns("credentials")}
            if "pop3_server" not in credential_existing:
                conn.execute(text("ALTER TABLE credentials ADD COLUMN pop3_server VARCHAR DEFAULT 'pop.gmail.com'"))

        if "test_case_runs" in inspector.get_table_names():
            run_existing = {col["name"] for col in inspector.get_columns("test_case_runs")}
            if "platform_config" not in run_existing:
                conn.execute(text("ALTER TABLE test_case_runs ADD COLUMN platform_config TEXT"))

        if "batch_test_targets" in inspector.get_table_names():
            batch_existing = {col["name"] for col in inspector.get_columns("batch_test_targets")}
            batch_guarded_columns = {
                "source_type": "VARCHAR DEFAULT 'manual'",
                "status": "VARCHAR DEFAULT 'New'",
                "failure_reason": "TEXT",
                "reviewer_id": "INTEGER",
                "case_id": "VARCHAR",
                "domain_context_json": "TEXT",
                "updated_at": "DATETIME",
            }
            for column_name, ddl in batch_guarded_columns.items():
                if column_name not in batch_existing:
                    conn.execute(text(f"ALTER TABLE batch_test_targets ADD COLUMN {column_name} {ddl}"))
            conn.execute(text("UPDATE batch_test_targets SET status = 'New' WHERE status IS NULL OR status = ''"))
            conn.execute(text("UPDATE batch_test_targets SET source_type = 'manual' WHERE source_type IS NULL OR source_type = ''"))

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

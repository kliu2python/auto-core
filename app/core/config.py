import os
import hashlib
import redis
from pathlib import Path
from openai import OpenAI

# Paths
BASE_DIR = Path(__file__).parent.parent.parent
PROMPTS_DIR = BASE_DIR / "prompts"
SCRIPTS_DIR = BASE_DIR / "scripts"
REPORTS_DIR = BASE_DIR / "reports"
KNOWLEDGE_DIR = BASE_DIR / "knowledge"

# Docker Host Path for volume mounting
REPORTS_HOST_PATH = os.getenv("REPORTS_HOST_PATH", "/home/fortinet/gui-automation-core/reports")
SCRIPTS_HOST_PATH = os.getenv("SCRIPTS_HOST_PATH", "/home/fortinet/gui-automation-core/scripts")
APP_HOST_PATH = os.getenv("APP_HOST_PATH", "/home/fortinet/gui-automation-core/app")

# Ensure directories exist
for d in [SCRIPTS_DIR, REPORTS_DIR, KNOWLEDGE_DIR]:
    d.mkdir(exist_ok=True)

# Redis Configuration
REDIS_MODE = os.getenv("REDIS_MODE", "standalone")
REDIS_HOST = os.getenv("REDIS_HOST", "10.160.13.16")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
MASTER_NAME = os.getenv("REDIS_MASTER_NAME", "mymaster")

if REDIS_MODE == "sentinel":
    from redis.sentinel import Sentinel
    sentinels_env = os.getenv("REDIS_SENTINELS", "sentinel1:26379,sentinel2:26379")
    sentinel_list = []
    for s in sentinels_env.split(','):
        parts = s.split(':')
        if len(parts) == 2:
            host, port = parts[0], int(parts[1]) # Force conversion to int
            sentinel_list.append((host, port))
    # Print for verification
    print(f"Connecting to Sentinels: {sentinel_list}")
    
    sentinel = Sentinel(sentinel_list, socket_timeout=10)
    redis_client = sentinel.master_for(MASTER_NAME, decode_responses=True)
else:
    redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

# Auth Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "cyberpunk-secret-key-2026")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 600

# API URLs for internal communication
INTERNAL_API_URL = os.getenv("INTERNAL_API_URL", "http://server:8000")
# The mobile api is typically at DeviceHub root, while /grid is for Appium
MOBILE_API_URL = os.getenv("MOBILE_API_URL", "https://devicehub.qa.fortinet-us.com")

# Mission Timeout Configuration
MISSION_TIMEOUT_SECONDS = int(os.getenv("MISSION_TIMEOUT_SECONDS", "1800"))  # 30 min default
MISSION_CHECK_INTERVAL = int(os.getenv("MISSION_CHECK_INTERVAL", "30"))  # 30 sec
DYNAMIC_STEP_MAX_ACTIONS = int(os.getenv("DYNAMIC_STEP_MAX_ACTIONS", "0"))  # 0 disables per-step action cap

# AI Configuration
OPENAI_BASE_URL = os.getenv(
    "OPENAI_BASE_URL",
    "https://api.fwb-aiserver.fortinet-us.com/v1",
)
AI_CHAT_MODEL = os.getenv(
    "fortiai180-multimodal",
    os.getenv("OPENAI_MODEL", "fortiai180-multimodal"),
)
AI_TEXT_MODEL = os.getenv("fortiai180-multimodal", "fortiai180-multimodal")

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY", "sk-deiISZGhETR2FVM5DLYJiQ"),
    base_url=OPENAI_BASE_URL
)

def load_prompt(filename: str) -> str:
    path = PROMPTS_DIR / filename
    return path.read_text(encoding="utf-8") if path.exists() else ""

def get_file_hash(path: Path):
    return hashlib.md5(path.read_bytes()).hexdigest()

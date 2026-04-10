import requests
from jose import jwt
from app.core.config import SECRET_KEY, ALGORITHM

token = jwt.encode({"sub": "admin_gemini"}, SECRET_KEY, algorithm=ALGORITHM)
headers = {"Authorization": f"Bearer {token}"}
res = requests.get("http://localhost:8000/scripts/script_d4743f9d", headers=headers)
print(res.status_code)
print(res.json())

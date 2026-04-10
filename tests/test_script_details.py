import pytest
from app.core.database import SessionLocal, User, Group
from app.core.config import SCRIPTS_DIR
import json
import os

def test_get_script_details():
    # 1. Setup mock script if not exists
    test_script_id = "test_script_unit"
    group_id = 1
    scope = "shared"
    group_dir = SCRIPTS_DIR / f"group_{group_id}"
    scope_dir = group_dir / scope
    scope_dir.mkdir(parents=True, exist_ok=True)
    
    py_path = scope_dir / f"{test_script_id}.py"
    json_path = scope_dir / f"{test_script_id}.json"
    
    py_path.write_text("print('hello')", encoding="utf-8")
    json_path.write_text(json.dumps({"goal": "test goal"}), encoding="utf-8")
    
    # 2. Test the API logic (direct function call instead of HTTP for simplicity in unit test)
    from app.api.routes import get_script_details
    # We need to mock current_user
    db = SessionLocal()
    user = db.query(User).first()
    
    import asyncio
    try:
        res = asyncio.run(get_script_details(test_script_id, current_user=user))
        assert res["script_id"] == test_script_id
        assert res["code"] == "print('hello')"
        assert res["metadata"]["goal"] == "test goal"
    finally:
        db.close()
        # Clean up
        py_path.unlink()
        json_path.unlink()

if __name__ == "__main__":
    test_get_script_details()
    print("Test passed!")

import pytest
import json
import os

@pytest.fixture
def config():
    config_path = os.path.join(os.path.dirname(__file__), "case_8998465f.json")
    if os.path.exists(config_path):
        with open(config_path, "r") as f:
            return json.load(f)
    return {}

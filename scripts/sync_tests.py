import os
import ast
import json
from pathlib import Path
from sqlalchemy.orm import Session
from app.core.database import SessionLocal, MetaTestCase, Group

BASE_DIR = Path(__file__).parent.parent
SCRIPTS_DIR = BASE_DIR / "scripts"

def extract_meta_testcases(file_path):
    """
    Parses a python file and finds functions decorated with @meta_testcase.
    Returns a list of extracted metadata and code.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        source = f.read()
    
    tree = ast.parse(source)
    extracted = []

    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for decorator in node.decorator_list:
                # Check for @meta_testcase or @registry.meta_testcase
                is_meta = False
                if isinstance(decorator, ast.Call):
                    func = decorator.func
                    if isinstance(func, ast.Name) and func.id == "meta_testcase":
                        is_meta = True
                    elif isinstance(func, ast.Attribute) and func.attr == "meta_testcase":
                        is_meta = True
                
                if is_meta:
                    # Extract decorator arguments
                    meta = {
                        "name": "Unknown",
                        "type": "action",
                        "tags": "",
                        "prereq": None,
                        "group_id": 1
                    }
                    
                    for arg in decorator.keywords:
                        if arg.arg == "name" and isinstance(arg.value, ast.Constant):
                            meta["name"] = arg.value.value
                        elif arg.arg == "type" and isinstance(arg.value, ast.Constant):
                            meta["type"] = arg.value.value
                        elif arg.arg == "tags" and isinstance(arg.value, ast.List):
                            tags = [elt.value for elt in arg.value.elts if isinstance(elt, ast.Constant)]
                            meta["tags"] = ",".join(tags)
                        elif arg.arg == "prereq" and isinstance(arg.value, ast.Constant):
                            meta["prereq"] = arg.value.value
                        elif arg.arg == "group_id" and isinstance(arg.value, ast.Constant):
                            meta["group_id"] = arg.value.value

                    # Extract the function body as steps (simplified representation)
                    # In a real SOAR system, you might want to extract specific logic blocks
                    # Here we take the docstring or the whole source as a reference
                    meta["steps_json"] = ast.get_source_segment(source, node)
                    extracted.append(meta)
    
    return extracted

def sync():
    db: Session = SessionLocal()
    try:
        total_synced = 0
        for root, _, files in os.walk(SCRIPTS_DIR):
            for file in files:
                if file.endswith(".py") and not file.startswith("__"):
                    path = Path(root) / file
                    cases = extract_meta_testcases(path)
                    
                    for case in cases:
                        # Upsert logic based on name and group_id
                        existing = db.query(MetaTestCase).filter(
                            MetaTestCase.name == case["name"],
                            MetaTestCase.group_id == case["group_id"]
                        ).first()
                        
                        if existing:
                            existing.type = case["type"]
                            existing.tags = case["tags"]
                            existing.prereq = case["prereq"]
                            existing.steps_json = case["steps_json"]
                        else:
                            new_case = MetaTestCase(
                                name=case["name"],
                                type=case["type"],
                                tags=case["tags"],
                                prereq=case["prereq"],
                                group_id=case["group_id"],
                                steps_json=case["steps_json"]
                            )
                            db.add(new_case)
                        
                        total_synced += 1
        
        db.commit()
        print(f"Successfully synced {total_synced} test cases to the database.")
    except Exception as e:
        db.rollback()
        print(f"Error during sync: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    sync()

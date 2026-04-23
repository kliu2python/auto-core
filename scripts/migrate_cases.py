
import os
import json
from pathlib import Path
from app.core.database import SessionLocal, ComposedTestCase, User, Group, MetaTestCase

def migrate():
    db = SessionLocal()
    scripts_dir = Path("scripts")
    
    admin = db.query(User).filter(User.role == 'admin').first()
    global_group = db.query(Group).filter(Group.name == 'Global').first()
    
    if not admin or not global_group:
        print("Admin user or Global group not found.")
        return

    # Look for all .json files in group subdirectories
    for json_file in scripts_dir.glob("group_*/*/*.json"):
        try:
            with open(json_file, 'r') as f:
                data = json.load(f)
            
            case_id = data.get("task_id", f"case_{json_file.stem}")
            
            # Check if exists
            existing = db.query(ComposedTestCase).filter(ComposedTestCase.id == case_id).first()
            if existing:
                print(f"Skipping {case_id}, already exists.")
                continue

            # Determine tags
            tags = ["Imported"]
            goal = data.get("goal", "").lower()
            if "login" in goal: tags.append("Type:Auth")
            if "create" in goal or "user" in goal: tags.append("Type:UserMgmt")
            if "fgt" in goal: tags.append("Product:FGT")
            if "fic" in goal: tags.append("Product:FIC")

            new_case = ComposedTestCase(
                id=case_id,
                name=data.get("goal", "Imported Script")[:50],
                url=data.get("url", ""),
                goal=data.get("goal", ""),
                steps_json=json.dumps(data.get("plan", {}).get("steps", [])),
                creator_id=admin.id,
                group_id=global_group.id,
                tags=",".join(tags)
            )
            db.add(new_case)
            print(f"Migrated: {case_id}")
        except Exception as e:
            print(f"Failed to migrate {json_file}: {e}")

    db.commit()
    db.close()

if __name__ == '__main__':
    migrate()

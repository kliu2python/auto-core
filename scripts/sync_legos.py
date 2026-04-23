
from app.core.database import SessionLocal, MetaTestCase, Group
from app.engine.soar.registry import registry
import json

def sync_legos():
    db = SessionLocal()
    blocks = registry.get_available_blocks()
    global_group = db.query(Group).filter(Group.name == 'Global').first()
    
    if not global_group:
        global_group = Group(name='Global')
        db.add(global_group)
        db.commit()
        db.refresh(global_group)

    for b in blocks:
        # Check if already exists
        existing = db.query(MetaTestCase).filter(MetaTestCase.name == b['action']).first()
        
        # Determine tags based on action name
        tags = []
        action_parts = b['action'].split('.')
        service = action_parts[0]
        method = action_parts[1]
        
        # Product Tag
        if service == 'fgt': tags.append('Product:FGT')
        elif service == 'web': tags.append('Product:Web')
        
        # Category/Action Tag
        if 'login' in method: tags.append('Type:Auth')
        elif 'admin' in method or 'user' in method: tags.append('Type:UserMgmt')
        
        tag_str = ",".join(tags)
        
        if not existing:
            lego = MetaTestCase(
                name=b['action'],
                type=service,
                tags=tag_str,
                group_id=global_group.id,
                steps_json=json.dumps({"description": b['description'], "parameters": b['parameters']})
            )
            db.add(lego)
            print(f"Added Lego: {b['action']} with tags [{tag_str}]")
        else:
            existing.tags = tag_str
            print(f"Updated Lego: {b['action']} with tags [{tag_str}]")
            
    db.commit()
    db.close()

if __name__ == '__main__':
    sync_legos()

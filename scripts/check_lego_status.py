import sys
import os
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from app.engine.soar.registry import registry
import json

def check_lego_status():
    print("=" * 60)
    print("SOAR LEGO COMPONENT STATUS (CODE LEVEL)")
    print("=" * 60)
    
    registry.reload()
    actions = registry._actions
    services = registry._services
    
    print(f"Total Services Discovered: {len(services)}")
    print(f"Total Actions Registered: {len(actions)}")
    print("-" * 60)
    
    # 1. Check File-based Services
    for svc_name, svc_cls in services.items():
        print(f"\n[SERVICE] {svc_name}")
        print(f"  Class: {svc_cls.__name__}")
        
        # Check for Locators
        if hasattr(svc_cls, "LOCATORS"):
            locators = getattr(svc_cls, "LOCATORS")
            print(f"  Locators Defined: {len(locators)}")
            for loc_name in locators.keys():
                print(f"    - {loc_name}")
        else:
            print("  Locators Defined: 0")
            
        print("  Actions:")
        for action_full_name, meta in actions.items():
            if meta['class'] == svc_cls:
                method_name = meta['method']
                schema = meta['schema']
                schema_name = schema.__name__ if schema else "None (kwargs)"
                print(f"    - {method_name}")
                print(f"      Full Name: {action_full_name}")
                print(f"      Request Schema: {schema_name}")

    # 2. Check Database Blocks
    try:
        from app.core.database import SessionLocal, MetaTestCase
        db = SessionLocal()
        db_blocks = db.query(MetaTestCase).all()
        print(f"\n[DATABASE] UI-Defined Blocks ({len(db_blocks)})")
        for b in db_blocks:
            is_in_registry = b.name in actions
            status = "Registered (File)" if is_in_registry else "UI-Only (DB)"
            print(f"    - {b.name}")
            print(f"      Status: {status}")
            if b.steps_json:
                snippet = b.steps_json[:50].replace("\n", " ") + "..."
                print(f"      Code Snippet: {snippet}")
        db.close()
    except Exception as e:
        print(f"\n[!] Error checking database blocks: {e}")
                
    print("\n" + "=" * 60)
    print("END OF STATUS REPORT")
    print("=" * 60)

if __name__ == "__main__":
    check_lego_status()

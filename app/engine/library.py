import os
import json
import shutil
import base64
from pathlib import Path
from app.core.config import client, load_prompt, LIB_DIR, REPORTS_DIR, get_file_hash

async def get_ai_description(image_path: Path) -> str:
    try:
        b64_image = base64.b64encode(image_path.read_bytes()).decode("utf-8")
        sys_prompt = load_prompt("vision_naming.md")
        response = client.chat.completions.create(
            model="fortiai180-multimodal",
            messages=[{"role": "system", "content": sys_prompt}, {"role": "user", "content": [{"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64_image}"}}]}],
            max_tokens=10
        )
        return response.choices[0].message.content.strip().replace('"', '').replace("'", "")
    except: return ""

async def sync_library():
    if not REPORTS_DIR.exists(): return
    
    existing_hashes = {}
    for img_file in LIB_DIR.rglob("*.png"):
        meta_file = img_file.with_suffix(".json")
        if meta_file.exists():
            try:
                m = json.loads(meta_file.read_text(encoding="utf-8"))
                existing_hashes[m["hash"]] = img_file.name
            except: pass

    for task_dir in REPORTS_DIR.iterdir():
        if not task_dir.is_dir(): continue
        elements_dir = task_dir / "elements"
        if not elements_dir.exists(): continue
        
        meta_map = {}
        group_id = None
        meta_file = task_dir / "metadata.json"
        if meta_file.exists():
            try:
                meta_data = json.loads(meta_file.read_text(encoding="utf-8"))
                group_id = meta_data.get("group_id")
                for s in meta_data.get("steps", []):
                    fname = os.path.basename(s.get("actual_crop_path", ""))
                    if fname: meta_map[fname] = s.get("element_name")
            except: pass

        if group_id is None: continue # Skip tasks without group assignment

        # Destination: group_{id}/shared/
        target_group_shared = LIB_DIR / f"group_{group_id}" / "shared"
        target_group_shared.mkdir(parents=True, exist_ok=True)

        for img_file in elements_dir.glob("*.png"):
            img_hash = get_file_hash(img_file)
            if img_hash in existing_hashes: continue

            friendly_name = meta_map.get(img_file.name)
            if not friendly_name or friendly_name.startswith(("btn_", "step_")):
                ai_name = await get_ai_description(img_file)
                friendly_name = ai_name if ai_name else f"elem_{img_hash[:8]}"
            
            safe_name = "".join([c if c.isalnum() or c in " _-" else "_" for c in friendly_name]).strip()
            target_path = target_group_shared / f"{safe_name}.png"
            counter = 1
            while target_path.exists():
                target_path = target_group_shared / f"{safe_name}_{counter}.png"
                counter += 1
            
            shutil.copy2(img_file, target_path)
            target_path.with_suffix(".json").write_text(json.dumps({
                "original_rel_path": f"{task_dir.name}/elements/{img_file.name}",
                "name": friendly_name,
                "hash": img_hash
            }), encoding="utf-8")
            existing_hashes[img_hash] = target_path.name

"""Local routine storage. Only safe named actions are supported."""
import json
from pathlib import Path
ROUTINE_FILE = Path("memory/robotics/routines.json")
ALLOWED = {"home", "open_gripper", "close_gripper", "wave"}
def load_routines():
    if not ROUTINE_FILE.exists(): return {}
    try: return json.loads(ROUTINE_FILE.read_text(encoding="utf-8"))
    except Exception: return {}
def save_routine(name, steps):
    clean_name = "".join(c for c in str(name).strip() if c.isalnum() or c in "_- ")[:40]
    if not clean_name or not isinstance(steps, list) or not steps:
        return False, "Provide a routine name and at least one step."
    safe_steps = []
    for step in steps:
        if not isinstance(step, dict): return False, "Each routine step must specify arm and action."
        arm, action = str(step.get("arm", "")).lower(), str(step.get("action", "")).lower()
        if arm not in {"left", "right", "both"} or action not in ALLOWED:
            return False, "Routine contains an unsupported arm or action."
        safe_steps.append({"arm": arm, "action": action})
    data = load_routines()
    data[clean_name] = safe_steps
    ROUTINE_FILE.parent.mkdir(parents=True, exist_ok=True)
    ROUTINE_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return True, f"Saved routine '{clean_name}'."
def get_routine(name): return load_routines().get(str(name), [])

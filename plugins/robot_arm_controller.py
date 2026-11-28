"""Mark-LVII plugin: control two SO-ARM101 Follower arms (simulation-first)."""
PLUGIN = {
    "name": "Robot Arm Controller",
    "description": ("Control the left and right SO-ARM101 Follower arms in simulation. "
                    "Supports status, home, open_gripper, close_gripper, wave, and emergency stop. "
                    "Physical hardware motion is disabled in this starter pack."),
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "command": {"type": "STRING", "description": "status, move, stop, or reset_stop"},
            "arm": {"type": "STRING", "description": "left, right, or both"},
            "action": {"type": "STRING", "description": "home, open_gripper, close_gripper, or wave"},
            "workspace_checked": {"type": "BOOLEAN", "description": "True only after checking the workspace before resetting the stop."}
        },
        "required": ["command"]
    }
}
_manager = None
def _get_manager():
    global _manager
    if _manager is None:
        from robotics.manager import RoboticsManager
        _manager = RoboticsManager()
    return _manager
def run(parameters: dict, player=None, session_memory=None) -> str:
    try:
        params = parameters or {}
        command = str(params.get("command", "status")).strip().lower()
        manager = _get_manager()
        if command == "status":
            from robotics.status import format_status
            return format_status(manager.status())
        if command == "stop":
            return manager.stop("JARVIS emergency stop")
        if command == "reset_stop":
            _, msg = manager.reset_stop(workspace_checked=bool(params.get("workspace_checked", False)))
            return msg
        if command == "move":
            arm = str(params.get("arm", "")).strip().lower()
            action = str(params.get("action", "")).strip().lower()
            from robotics.coordination import validate_side
            from robotics.movement import validate_action
            side, side_msg = validate_side(arm)
            if side is None: return side_msg
            safe_action, action_msg = validate_action(action)
            if safe_action is None: return action_msg
            _, msg = manager.move(side, safe_action)
            return msg
        return "Unknown command. Use status, move, stop, or reset_stop."
    except Exception as exc:
        return f"Robot arm controller error: {type(exc).__name__}: {exc}"

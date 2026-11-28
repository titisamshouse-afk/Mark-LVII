"""Named movement validation; no raw joint angles are accepted in this starter."""
ALLOWED_ACTIONS = {"home", "open_gripper", "close_gripper", "wave"}
def validate_action(action):
    action = str(action or "").strip().lower()
    if action not in ALLOWED_ACTIONS:
        return None, "Action not allowed. Choose home, open_gripper, close_gripper, or wave."
    return action, "ok"

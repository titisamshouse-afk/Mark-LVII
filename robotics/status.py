"""Human-readable robotics status formatting."""
def format_status(status):
    lines = [f"Robotics mode: {status.get('mode', 'unknown')}"]
    safety = status.get("safety", {})
    lines.append("Emergency stop: " + ("ACTIVE" if safety.get("emergency_stopped") else "not active"))
    for side, arm in status.get("arms", {}).items():
        lines.append(f"{side.title()} follower: {arm.get('mode')} | pose={arm.get('pose', 'n/a')} | gripper={arm.get('gripper', 'n/a')}")
    return "\n".join(lines)

"""Dual-follower coordination helpers."""
def validate_side(side):
    side = str(side or "").strip().lower()
    if side not in {"left", "right", "both"}: return None, "Arm must be left, right, or both."
    return side, "ok"
def handoff_readiness():
    return False, ("Object handoff is not enabled yet. It requires verified camera/object positioning, "
                   "calibrated arms, collision checks, and supervised testing.")

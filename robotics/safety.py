"""Safety interlocks shared by simulated and future hardware controllers."""
from dataclasses import dataclass
from threading import RLock
@dataclass
class SafetyState:
    emergency_stopped: bool = False
    reason: str = ""
class SafetyController:
    def __init__(self):
        self._state = SafetyState()
        self._lock = RLock()
    def check_motion_allowed(self):
        with self._lock:
            if self._state.emergency_stopped:
                return False, f"Emergency stop is active: {self._state.reason or 'stopped'}"
            return True, "ok"
    def emergency_stop(self, reason="Stop requested"):
        with self._lock:
            self._state.emergency_stopped = True
            self._state.reason = str(reason)[:160]
            return "Emergency stop latched. Check both arms and the workspace before resetting."
    def reset(self, workspace_checked=False):
        with self._lock:
            if not workspace_checked:
                return False, "Reset refused. First check that both arms and the workspace are safe."
            self._state = SafetyState()
            return True, "Emergency stop reset."
    def status(self):
        with self._lock:
            return {"emergency_stopped": self._state.emergency_stopped, "reason": self._state.reason}

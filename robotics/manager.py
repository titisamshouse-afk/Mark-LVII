"""Coordinates the two follower arms."""
from .configuration import RoboticsConfig
from .safety import SafetyController
from .arm import Arm
from .simulation import SimulatedArmDriver
from .hardware import HardwareArmDriver
class RoboticsManager:
    def __init__(self, config=None):
        self.config = config or RoboticsConfig.load()
        self.safety, self.arms = SafetyController(), {}
        for side in ("left", "right"):
            arm_cfg = self.config.arms[side]
            if self.config.simulation or not self.config.hardware_enabled:
                driver = SimulatedArmDriver(f"{side}_follower")
            else:
                driver = HardwareArmDriver(f"{side}_follower", arm_cfg)
            self.arms[side] = Arm(f"{side}_follower", driver)
    def status(self):
        return {"mode": "simulation" if self.config.simulation or not self.config.hardware_enabled else "hardware",
                "safety": self.safety.status(),
                "arms": {side: arm.status() for side, arm in self.arms.items()}}
    def move(self, side, action):
        allowed, message = self.safety.check_motion_allowed()
        if not allowed: return False, message
        if side not in ("left", "right", "both"): return False, "Choose left, right, or both."
        targets = ("left", "right") if side == "both" else (side,)
        results, ok_all = [], True
        for target in targets:
            ok, msg = self.arms[target].move_action(action, self.config.max_speed_scale)
            results.append(msg)
            ok_all = ok_all and ok
        return ok_all, " | ".join(results)
    def stop(self, reason="Stop requested"):
        self.safety.emergency_stop(reason)
        return "Emergency stop latched. " + " ".join(self.arms[s].stop()[1] for s in ("left", "right"))
    def reset_stop(self, workspace_checked=False):
        ok, msg = self.safety.reset(workspace_checked=workspace_checked)
        if ok:
            for arm in self.arms.values():
                if hasattr(arm.driver, "reset_stop"): arm.driver.reset_stop()
        return ok, msg

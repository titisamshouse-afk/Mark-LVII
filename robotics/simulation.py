"""Safe simulated arm driver. Never connects to motors or serial ports."""
class SimulatedArmDriver:
    ACTIONS = {"home", "open_gripper", "close_gripper", "wave"}
    def __init__(self, name):
        self.name, self.pose, self.gripper = name, "home", "unknown"
        self.last_action, self.stopped = "idle", False
    def move_action(self, action, speed_scale=0.10):
        if action not in self.ACTIONS:
            return False, f"Unsupported action '{action}'. Allowed: {', '.join(sorted(self.ACTIONS))}."
        if self.stopped: return False, f"{self.name}: stopped. Reset the emergency stop first."
        self.last_action = action
        if action == "home": self.pose = "home"
        elif action == "open_gripper": self.gripper = "open"
        elif action == "close_gripper": self.gripper = "closed"
        elif action == "wave": self.pose = "wave (simulated)"
        return True, f"{self.name}: simulated '{action}' at speed scale {speed_scale:.2f}. No hardware moved."
    def stop(self):
        self.stopped, self.last_action = True, "stop"
        return True, f"{self.name}: simulation stopped."
    def reset_stop(self): self.stopped = False
    def status(self):
        return {"name": self.name, "mode": "simulation", "pose": self.pose,
                "gripper": self.gripper, "last_action": self.last_action, "stopped": self.stopped}

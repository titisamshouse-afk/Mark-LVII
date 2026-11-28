"""Deliberately disabled hardware adapter until exact hardware is verified."""
class HardwareArmDriver:
    def __init__(self, name, config):
        self.name, self.config = name, config
    def move_action(self, action, speed_scale=0.05):
        return False, (f"{self.name}: hardware control is not implemented/enabled. Use simulation "
                       "until controller, calibration, limits, power, and driver are verified.")
    def stop(self):
        return True, f"{self.name}: no hardware driver is active; use the physical power disconnect if connected."
    def status(self):
        return {"name": self.name, "mode": "hardware-blocked",
                "port_configured": bool(self.config.get("port")),
                "calibrated": bool(self.config.get("calibrated")), "hardware_enabled": False}

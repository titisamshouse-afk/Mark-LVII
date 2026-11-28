"""Arm abstraction. Hardware movement is never performed here directly."""
class Arm:
    def __init__(self, name, driver):
        self.name, self.driver = name, driver
    def status(self): return self.driver.status()
    def move_action(self, action, speed_scale=0.10):
        return self.driver.move_action(action, speed_scale=speed_scale)
    def stop(self): return self.driver.stop()

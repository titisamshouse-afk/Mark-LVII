"""Safe smoke test: simulation only; no hardware connection."""
from robotics.manager import RoboticsManager
def main():
    manager = RoboticsManager()
    print("INITIAL STATUS")
    print(manager.status())
    print("\nMOVE BOTH TO HOME")
    print(manager.move("both", "home"))
    print("\nOPEN LEFT GRIPPER")
    print(manager.move("left", "open_gripper"))
    print("\nSTOP")
    print(manager.stop("test"))
    print("\nSTATUS AFTER STOP")
    print(manager.status())
if __name__ == "__main__": main()

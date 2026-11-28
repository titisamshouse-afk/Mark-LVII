"""Safe configuration for two SO-ARM101 follower arms."""
from dataclasses import dataclass, field
from pathlib import Path
import json
@dataclass
class ArmConfig:
    name: str
    role: str = "follower"
    enabled: bool = True
    port: str | None = None
    calibrated: bool = False
@dataclass
class RoboticsConfig:
    simulation: bool = True
    hardware_enabled: bool = False
    max_speed_scale: float = 0.10
    require_confirmation_for_motion: bool = True
    arms: dict = field(default_factory=lambda: {
        "left": ArmConfig(name="left_follower").__dict__,
        "right": ArmConfig(name="right_follower").__dict__,
    })
    @classmethod
    def load(cls, path=None):
        path = Path(path) if path else Path("memory/robotics/config.json")
        if not path.exists(): return cls()
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
            cfg = cls()
            cfg.simulation = bool(raw.get("simulation", True))
            cfg.hardware_enabled = bool(raw.get("hardware_enabled", False))
            cfg.max_speed_scale = min(max(float(raw.get("max_speed_scale", 0.10)), 0.01), 0.10)
            cfg.require_confirmation_for_motion = True
            for side in ("left", "right"):
                incoming = raw.get("arms", {}).get(side, {})
                cfg.arms[side]["port"] = incoming.get("port")
                cfg.arms[side]["calibrated"] = bool(incoming.get("calibrated", False))
                cfg.arms[side]["enabled"] = bool(incoming.get("enabled", True))
            return cfg
        except Exception:
            return cls()
    def save(self, path=None):
        path = Path(path) if path else Path("memory/robotics/config.json")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({
            "simulation": self.simulation, "hardware_enabled": self.hardware_enabled,
            "max_speed_scale": self.max_speed_scale, "require_confirmation_for_motion": True,
            "arms": self.arms,
        }, indent=2), encoding="utf-8")

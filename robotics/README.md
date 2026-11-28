# JARVIS Dual-Arm Robotics

Simulation-first controller structure for two SO-ARM101 Follower arms only. Leader arms are not part of JARVIS control.

## Safety and current limits
- Simulation is enabled by default.
- Physical hardware motion is disabled; hardware.py is a blocking placeholder.
- No serial ports, baud rates, servo IDs, calibration values, or motor limits are guessed.
- Emergency stop latches until an intentional reset after checking the workspace.
- A software stop is not a substitute for a reachable physical power disconnect.
- Camera-assisted picking and object handoff are not implemented yet.

## Plugin commands
The plugin exposes status, move, stop, and reset_stop. Named move actions: home, open_gripper, close_gripper, wave. Arm selector: left, right, both.

Example arguments:
- {"command":"status"}
- {"command":"move","arm":"both","action":"home"}
- {"command":"move","arm":"left","action":"open_gripper"}
- {"command":"stop"}
- {"command":"reset_stop","workspace_checked":true}

## Test
From the repository root, run: python test_robotics_simulation.py

This test only runs the simulation. It does not connect to or move real hardware.

## Before physical operation
Confirm the exact controller board model, power supply, firmware, USB connection and port names. Calibrate each follower separately, establish safe joint limits, secure the bases, and test at low speed with adult supervision. Do not enable hardware by changing config flags; the actual hardware adapter must first be implemented and reviewed for the exact controller.

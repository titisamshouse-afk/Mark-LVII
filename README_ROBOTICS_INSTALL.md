# JARVIS Robotics — installation notes

The dual-arm plugin is auto-discovered from plugins/ by Mark-LVII. The helper package lives in robotics/.

Simulation is the default. Hardware is intentionally blocked pending verification of the exact SO-ARM101 follower controller board, power supply, firmware, serial ports and calibration.

Run the safe simulation check from the repository root:
python test_robotics_simulation.py

Commands: status, move (left/right/both + home/open_gripper/close_gripper/wave), stop, reset_stop.

This subsystem controls the two Follower arms only. Leader arms are not connected to JARVIS. Camera-assisted picking and object handoff are future work.

# Odometry practical

- Skill: Odometry (`prog-auto-odometry`)
- You need: Autonomous by distance and angle
- Hardware: greenbot, with its NavX ([LABBOT.md](../LABBOT.md))
- How to run it: [../README.md](../README.md)

## Overview

In the Distance and angle practical, each command knew how far it had gone, but the robot never knew **where it was**. Small errors added up over a routine, and the robot couldn't drive to a place on the field. Odometry fixes that. Every loop it reads how far each side has moved and which way the robot faces, and works out the robot's position: a `Pose2d` with x and y in metres and a rotation.

The field's coordinates follow WPILib: x along the field, y across it, and angles counter-clockwise from the x axis. `drive_distance`, `turn_by` and `square` from the last practical are in [commands.py](challenge/commands.py), done for you. The drivetrain gives you `get_left_distance()`, `get_right_distance()` and `get_rotation()`.

Read [WPILib: Differential drive odometry](https://docs.wpilib.org/en/stable/docs/software/kinematics-and-odometry/differential-drive-odometry.html) and [the Field2d widget](https://docs.wpilib.org/en/stable/docs/software/dashboards/glass/field2d-widget.html).

## Steps

### O.1 Create the odometry ([drivetrain.py](challenge/subsystems/drivetrain.py))

- Make a `DifferentialDriveOdometry` from the gyro and both encoders as they read now.

### O.2 Keep it up to date ([drivetrain.py](challenge/subsystems/drivetrain.py))

- In `periodic()`, update the odometry every loop with the rotation and both distances.
- Return its pose from `get_pose()`.

### O.3 Tell it where the robot is ([drivetrain.py](challenge/subsystems/drivetrain.py))

At the start of a match, the robot is placed on a known spot. `reset_pose(pose)` tells odometry "the robot is here now".

- Reset the odometry to `pose`. Don't zero the encoders or the gyro: odometry takes their current readings and counts from there.

### O.4 Show it on the dashboard ([drivetrain.py](challenge/subsystems/drivetrain.py))

- Make a `wpilib.Field2d`, put it on the dashboard as `Field`, and set the robot's pose on it every loop.

### O.5 Go to a point ([commands.py](challenge/commands.py))

`go_to(drivetrain, target)` turns to face a point on the field, then drives to it.

- The turn and the distance depend on where the robot is **when the command starts**, not when it's made. Build the real command then, with a `commands2.DeferredCommand`.
- `target - pose.translation()` is the way from the robot to the target. `Rotation2d(x, y)` is the direction of that, and `.norm()` is how far it is.

## Show it

1. `python -m robotpy test` passes.
2. Run `python -m robotpy sim` and open **NetworkTables > SmartDashboard > Field**. Run the square and "Wander, then go back to the start" from the `Auto` chooser, and watch the robot on the field.
3. On greenbot, with a mentor and space:
   - Mark a start spot and set `START_X`, `START_Y` and `START_HEADING` for it.
   - Run Wander, then go back: the robot should come back to the mark. Measure how far off it is.
   - Push the robot sideways by hand while it's disabled, and see what odometry thinks happened.

Then a programming mentor asks you a few questions about how your code works.

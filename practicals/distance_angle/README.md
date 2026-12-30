# Distance and angle practical

- Skill: Autonomous by distance and angle (`prog-auto-closed-loop`)
- You need: Autonomous routines, and PID and closed-loop control
- Hardware: greenbot, with its NavX ([LABBOT.md](../LABBOT.md))
- How to run it: [../README.md](../README.md)

## Overview

In the Autonomous practical, Two piece ended in a different place on a tired battery. Timed driving is **open-loop**: it never checks where the robot is. Here you'll close the loop. The robot measures how far it has gone with the drive encoders, and which way it's facing with the gyro (the NavX), and keeps correcting until it's there.

The drivetrain in [drivetrain.py](challenge/subsystems/drivetrain.py) is done for you: `drive(left, right)`, `get_distance()` in metres and `get_heading()` in degrees. Headings use WPILib's convention, so **counter-clockwise (left) is positive**, and they run from -180 to 180. Your code goes in [commands.py](challenge/commands.py), and the gains are in [constants.py](challenge/constants.py).

Read [WPILib: PID control in WPILib](https://docs.wpilib.org/en/stable/docs/software/advanced-controls/controllers/pidcontroller.html).

## Steps

### D.1 Drive a distance

`drive_distance(drivetrain, meters)` returns a command that drives straight `meters` and ends there.

- Use a `PIDController` with `constants.DISTANCE_KP`. Its setpoint is where the robot is **when the command starts**, plus `meters`. Set it in the first part of the command, not when the command is made.
- Every loop, drive both sides at the controller's output, limited by `clamp()`.
- End when the controller is at its setpoint. Set a tolerance on the distance **and** the speed, so it doesn't end while still rolling past.
- Stop the motors when it ends, or is interrupted (`finallyDo`).

### D.2 Turn by an angle

`turn_by(drivetrain, degrees)` does the same with the heading: one side forward and the other back.

- Use `constants.TURN_KP` and the turn tolerances.
- 170 + 20 is -170, not 190. Tell the controller the input wraps round (`enableContinuousInput`), so it takes the short way.

### D.3 Hold the heading

With one side weaker than the other, a robot driving straight pulls to one side.

- In `drive_distance`, add a second `PIDController` (`constants.HEADING_KP`) that holds the heading the robot had when it started. Add its correction to one side and take it from the other.

### D.4 A square

- `square(drivetrain, side_m)`: four times, drive `side_m` and then turn left 90 degrees. It should end where it started.

## Show it

1. `python -m robotpy test` passes. Some checks run on a 9.5 V battery, and one with the left side 15% weaker.
2. Run `python -m robotpy sim`, pick routines on the `Auto` chooser, and watch `Drivetrain/Distance (m)` and `Drivetrain/Heading (deg)`.
3. On greenbot, with a mentor and space:
   - Check `GEAR_RATIO`, `WHEEL_DIAMETER_M` and `TRACK_WIDTH_M` against the robot, and measure a 2 m drive with a tape measure.
   - Run the square on a full battery and a tired one, and mark where it ends both times. Compare with the timed Two piece.
   - Tune the gains if it's slow, or overshoots.

Then a programming mentor asks you a few questions about how your code works.

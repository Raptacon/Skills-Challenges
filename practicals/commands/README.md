# Commands practical

- Skill: Commands v2 (`prog-commands-v2`)
- You need: the Cone drill (steps 1 and 2)
- Hardware: greenbot ([LABBOT.md](../LABBOT.md))
- How to run it: [../README.md](../README.md)

## Overview

[old_robot.py](challenge/old_robot.py) is greenbot written the old way: one `TimedRobot` with everything in `teleopPeriodic` and `autonomousPeriodic`. It has tank drive, slow mode, a stop button and two autos. It works, but each new feature makes those methods longer and harder to change. The autos are a pile of timers.

Your job is to rebuild the same robot command-based. The drivetrain's actions become **commands**, buttons become **triggers**, and the autos become **compositions** of smaller commands. The hardware setup in [drivetrain.py](challenge/subsystems/drivetrain.py) is done for you: `drive(left, right)` and `stop()` are there to use.

Read [WPILib: Command-Based Programming](https://docs.wpilib.org/en/stable/docs/software/commandbased/index.html), especially *Commands*, *Command Compositions* and *Binding Commands to Triggers*.

## Steps

### C.1 A tank drive command ([drivetrain.py](challenge/subsystems/drivetrain.py))

`tank_drive_command(left, right)` gets two **suppliers**: functions that return the current stick value each time you call them.

- Return a command that drives with the suppliers' values, and keeps reading them for as long as it runs. The subsystem's `self.run()` makes a command that requires the drivetrain.

### C.2 The default command ([robot.py](challenge/robot.py))

- Make tank drive with the left and right sticks the drivetrain's default command, so it runs whenever nothing else needs the drivetrain. The `stick()` helper flips the sign and applies the deadband.

### C.3 Slow mode ([robot.py](challenge/robot.py))

- While the right bumper is held, drive at `constants.SLOW_SCALE` of the stick values. When it's let go, go back to full speed.

### C.4 Drive for a time ([drivetrain.py](challenge/subsystems/drivetrain.py))

- Return a command from `drive_for_command(speed, seconds)` that drives straight at `speed`, ends after `seconds`, and leaves the motors stopped. Look at `withTimeout()` and `andThen()`.

### C.5 Turn for a time ([drivetrain.py](challenge/subsystems/drivetrain.py))

- The same for `turn_for_command(speed, seconds)`: it turns in place, and a positive speed turns right.

### C.6 The autos ([robot.py](challenge/robot.py))

Build each auto from C.4 and C.5. Don't use timers.

- `square_auto`: four times, drive 1 s and then turn 0.5 s.
- `wait_then_drive_auto`: wait 2 s, then drive 1.5 s.
- `make_auto_chooser`: a `wpilib.SendableChooser` with both autos, "Wait then drive" as the default, put on the dashboard as `Auto`.

### C.7 Stop ([robot.py](challenge/robot.py))

- Pressing B stops whatever the drivetrain is doing, even in the middle of a drive command. `drivetrain.stop_command()` is there to use. Why does that work when a plain `InstantCommand(drivetrain.stop)` doesn't?

## Show it

1. `python -m robotpy test` passes.
2. Run `python -m robotpy sim`. Drive with the sticks, hold the right bumper, and press B while an auto is running. Pick each auto on the dashboard's `Auto` chooser and run it in Autonomous.
3. Deploy to greenbot, on blocks first, then on the floor with a mentor. Drive it, run both autos, and stop one partway through with B.

Then a mentor or programming lead asks you a few questions about how your code works.

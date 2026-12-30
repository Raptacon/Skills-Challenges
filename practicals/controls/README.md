# Controls practical

- Skill: Controls mapping (`prog-controls-mapping`)
- You need: Commands v2
- Hardware: greenbot, with two Xbox controllers ([LABBOT.md](../LABBOT.md))
- How to run it: [../README.md](../README.md)

## Overview

At competition, two people control the robot. The **driver** (controller 0) drives it. The **operator** (controller 1) runs everything else. Mapping controls is choosing which stick, button or trigger does what, so the drive team can drive by feel and never has to think about it.

You'll add arcade drive, a button that switches to tank drive and back, a trigger for precise driving, and operator D-pad nudges. The drivetrain already has tank drive and timed driving from the Commands practical.

Read [WPILib: Joysticks](https://docs.wpilib.org/en/stable/docs/software/basic-programming/joystick.html) and [Binding commands to triggers](https://docs.wpilib.org/en/stable/docs/software/commandbased/binding-commands-to-triggers.html).

## Steps

### K.1 Arcade drive ([drivetrain.py](challenge/subsystems/drivetrain.py))

Arcade drive uses one value for forward/back and another for turning, like a video game. `wpilib.drive.DifferentialDrive.arcadeDriveIK(forward, rotation, squareInputs)` turns those into a left and a right speed.

- Return a command from `arcade_drive_command(forward, turn)` that drives with arcade drive and reads both suppliers every loop.
- A positive `turn` must turn **right**. Check which way WPILib's rotation goes.
- Square the inputs, so small stick movements give fine control.

### K.2 The driver's default ([robot.py](challenge/robot.py))

- Make arcade drive the default command: the driver's left stick Y drives forward and back, and the right stick X turns. Pushing a stick forward reads negative. Use `stick()` for the deadband. Name the command `"Arcade"` with `withName()`, so the dashboard can show it.

### K.3 Switch to tank and back ([robot.py](challenge/robot.py))

- The driver's Y button switches to tank drive (`tank_drive_command`), and Y again switches back to arcade. Name it `"Tank"`.

### K.4 Precision mode ([robot.py](challenge/robot.py))

- While the driver's right trigger is pulled past `constants.TRIGGER_THRESHOLD`, drive arcade with both sticks scaled by `constants.PRECISION_SCALE`. Name it `"Precision"`.

### K.5 Operator nudges ([robot.py](challenge/robot.py))

- On the **operator's** controller, D-pad up nudges the robot forward and D-pad down nudges it back: `drive_for_command` at `constants.NUDGE_SPEED` for `constants.NUDGE_SECONDS`.

## Show it

1. `python -m robotpy test` passes.
2. Run `python -m robotpy sim` with two controllers, or one controller and the keyboard as joystick 1. Drive, switch to tank and back with Y, and watch `Drivetrain/Command` on the dashboard change between Arcade, Tank and Precision.
3. Deploy to greenbot, on blocks and then on the floor with a mentor. Drive in each mode, and have a second person nudge it with the D-pad.

Then a mentor or programming lead asks you a few questions about how your code works.

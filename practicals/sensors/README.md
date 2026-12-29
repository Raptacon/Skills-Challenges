# Sensors practical

- Skill: Sensor programming (`prog-sensors`)
- You need: the Cone drill (steps 1 and 2)
- Hardware: labbot with a breakbeam and an encoder ([LABBOT.md](../LABBOT.md))
- How to run it: [../README.md](../README.md)

## Overview

An intake has a breakbeam across its mouth, and a wheel with an encoder on it. Your code tells the robot when a game piece is in the beam, how far the wheel has turned in inches, and how many pieces have gone past. It puts all three on the dashboard. Then it uses the breakbeam as a trigger to start a command.

All the code is in [subsystems/sensors.py](challenge/subsystems/sensors.py) and [robot.py](challenge/robot.py). The wiring numbers are in [constants.py](challenge/constants.py).

## Steps

### S.1 The breakbeam ([sensors.py](challenge/subsystems/sensors.py))

A breakbeam is two parts: an emitter that shines infrared light, and a receiver that reports whether it can see the light. The receiver plugs into a digital input (DIO) on the robot controller.

- Create a `wpilib.DigitalInput` on `constants.BREAKBEAM_DIO` and store it in `self.breakbeam`.

### S.2 The encoder ([sensors.py](challenge/subsystems/sensors.py))

The encoder uses two DIO channels (A and B), so it can tell which way the wheel turns. It counts 2048 times per turn of the wheel.

- Create a `wpilib.Encoder` on `constants.ENCODER_A_DIO` and `constants.ENCODER_B_DIO`, and store it in `self.encoder`.
- Use `setDistancePerPulse()` so that `getDistance()` reads inches. `constants.py` has what you need.

### S.3 Is the beam broken? ([sensors.py](challenge/subsystems/sensors.py))

`self.breakbeam.get()` is `True` while the receiver can see the emitter.

- Return `True` from `is_beam_broken()` when something is blocking the beam.

### S.4 Distance ([sensors.py](challenge/subsystems/sensors.py))

- Return the distance the wheel has turned, in inches.

### S.5 Count the pieces ([sensors.py](challenge/subsystems/sensors.py))

`periodic()` runs every 20 ms, 50 times a second. A piece takes many loops to pass through the beam.

- Add one to `self.pieces` for each piece that goes past, no matter how many loops it takes. `self.was_broken` is there to help.

### S.6 The dashboard ([sensors.py](challenge/subsystems/sensors.py))

Publish these with `wpilib.SmartDashboard`:

| Key | Type | Value |
|---|---|---|
| `Sensors/Beam broken` | boolean | is the beam broken |
| `Sensors/Distance (in)` | number | the distance in inches |
| `Sensors/Pieces` | number | the piece count |

### S.7 A trigger ([robot.py](challenge/robot.py))

Sensors can start commands the same way buttons do. A `commands2.button.Trigger` takes any function that returns `True` or `False`.

- In `configure_bindings()`, reset the distance (`sensors.reset_distance`) each time the beam goes from clear to broken.

## Show it

1. `python -m robotpy test` passes.
2. Run `python -m robotpy sim`. In the simulator's DIO panel, toggle DIO 0 to break the beam, and watch the three values change on the dashboard (open **NetworkTables > SmartDashboard**). Enable the robot in Teleop to see the trigger reset the distance.
3. Deploy to labbot and show it with the real breakbeam and encoder: pass your hand through the beam, turn the wheel one full turn by hand, and read the dashboard. The wiring is in [LABBOT.md](../LABBOT.md).

Then a mentor or programming lead asks you a few questions about how your code works.

# State machines practical

- Skill: State machines (`prog-state-machines`)
- You need: Sensor programming. Commands v2 helps: this practical builds every state out of commands.
- Hardware: labbot with a breakbeam, a TalonFX roller and an addressable LED strip ([LABBOT.md](../LABBOT.md))
- How to run it: [../README.md](../README.md)
- Based on the team's [breakbeam and LEDs challenge](../../state_machines/)

## Overview

A state machine is a robot part that is always in exactly one **state**, does that state's **actions**, and moves to another state when one of the state's **exits** happens. Intakes, shooters and climbers on a competition robot are usually state machines, and the LEDs show the drivers which state they're in.

This intake has four states:

| State | Intake | LEDs | Exits |
|---|---|---|---|
| `EMPTY` | stopped | blue | the operator holds A: `INTAKING` |
| `INTAKING` | pulling in | yellow | the beam breaks: `HOLDING`; 3 s with no piece: `EMPTY` |
| `HOLDING` | stopped | green | the operator presses B: `EJECTING`; the beam clears (the piece fell out): `EMPTY` |
| `EJECTING` | pushing out | purple | the beam clears, then 0.25 s more: `EMPTY` |

```
EMPTY ---(hold A)---> INTAKING ---(beam broken)---> HOLDING ---(press B)---> EJECTING
  ^                       |                            |                        |
  +----(3 s, no piece)----+                            |                        |
  +-----------------(beam clear: the piece fell out)---+                        |
  +---------------------------(beam clear, then 0.25 s)-------------------------+
```

Each state is one command: its actions **raced** against its exits. The first exit to finish ends the race, and on its way out it sets the next state. A `select` command runs whichever state is current, and `repeatedly()` starts it again each time a state ends.

The code is in [state_machine.py](challenge/state_machine.py), [subsystems/intake.py](challenge/subsystems/intake.py), [subsystems/leds.py](challenge/subsystems/leds.py) and [robot.py](challenge/robot.py). The wiring and colors are in [constants.py](challenge/constants.py).

## Steps

### SM.1 Is there a piece? ([intake.py](challenge/subsystems/intake.py))

The breakbeam's receiver reads `True` while it can see the emitter.

- Return `True` from `has_piece()` while a game piece is blocking the beam.

### SM.2 The LEDs ([leds.py](challenge/subsystems/leds.py))

An addressable strip lets every LED be its own color. Your code fills a buffer, one `LEDData` per LED, and then sends the whole buffer to the strip.

- In `set_color()`, set every LED in `self.buffer` to `color` (`setRGB`), then send the buffer with `self.strip.setData()`.

### SM.3 Intaking ([state_machine.py](challenge/state_machine.py))

Read the `EMPTY` state in `state_command()` first. It's done for you and shows the pattern:

```python
commands2.cmd.race(
    self.actions(speed, color),                                # the actions: never end by themselves
    commands2.cmd.waitUntil(condition).andThen(self.go(next)), # an exit
)
```

- Write `INTAKING`: pull in at `constants.INTAKE_SPEED` and show `INTAKING_COLOR`. Go to `HOLDING` when a piece breaks the beam, and back to `EMPTY` if none arrives in `constants.INTAKE_TIMEOUT` seconds (`commands2.cmd.waitSeconds`).

### SM.4 Holding ([state_machine.py](challenge/state_machine.py))

- Write `HOLDING`: stop the intake and show `HOLDING_COLOR`. Go to `EJECTING` when the operator asks (`self.want_eject`). If the beam clears on its own, the piece fell out: go to `EMPTY`.

### SM.5 Ejecting ([state_machine.py](challenge/state_machine.py))

- Write `EJECTING`: push out at `constants.EJECT_SPEED` and show `EJECTING_COLOR`. When the beam clears, keep pushing for `constants.EJECT_EXTRA` seconds so the piece is all the way out, then go to `EMPTY`. An exit can be a chain: `waitUntil(...).andThen(waitSeconds(...)).andThen(self.go(...))`.

### SM.6 The machine ([state_machine.py](challenge/state_machine.py))

- `start()`: the robot may be turned on with a piece already in. Set the first state (`self.set_state`) from what the beam sees.
- `command()`: run `start()` once, then run the current state's command over and over. Build a dictionary of every state's command, then use `commands2.cmd.select(states, lambda: self.state)` and `.repeatedly()`.

### SM.7 Run it in Teleop ([robot.py](challenge/robot.py))

- In `configure_bindings()`, run `machine.command()` while Teleop is enabled. A `commands2.button.Trigger` can take `wpilib.DriverStation.isTeleopEnabled`.

## Show it

1. `python -m robotpy test` passes.
2. Run `python -m robotpy sim`. Enable Teleop, and plug in a controller or use the simulator's keyboard joystick on port 0. Hold A, then toggle DIO 0 to break the beam, then press B and clear the beam. Watch `Intake/State` on the dashboard (**NetworkTables > SmartDashboard**) and the strip in the simulator's **Addressable LEDs** window. Try the timeout and the piece falling out too.
3. Deploy to labbot and do the same with a real game piece (or your hand) in the beam. The wiring is in [LABBOT.md](../LABBOT.md).

Then a mentor or programming lead asks you a few questions about how your code works.

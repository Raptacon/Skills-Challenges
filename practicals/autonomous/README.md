# Autonomous practical

- Skill: Autonomous routines (`prog-autonomous`)
- You need: Commands v2
- Hardware: greenbot with an intake motor ([LABBOT.md](../LABBOT.md))
- How to run it: [../README.md](../README.md)

## Overview

In autonomous, the robot runs by itself, with no driver. These routines are **open-loop**: they run each step for a set time and don't measure where the robot ends up. That's quick to write and a good start. The Expert autonomous skills (distance and angle, odometry, path following) make them accurate.

You'll build routines out of the commands the drivetrain and intake already have, using the four ways commands combine:

| Composition | Runs | Ends when |
|---|---|---|
| `sequence(a, b)` | one after the other | the last one ends |
| `parallel(a, b)` | together | **all** of them end |
| `race(a, b)` | together | **any** of them ends |
| `a.deadlineFor(b)` | together | `a` ends (it's the deadline) |

`drive_for_command`, `turn_for_command` and `intake.run_command(speed)` are written for you. `run_command` never ends by itself: something else has to stop it. `eject()` is an example routine.

Read [WPILib: Command compositions](https://docs.wpilib.org/en/stable/docs/software/commandbased/command-compositions.html).

All your code goes in [autos.py](challenge/autos.py).

## Steps

### A.1 Score and leave

- Eject the preloaded game piece, then back away at `AUTO_SPEED` for 2 s.

### A.2 Drive and intake

- Drive forward for `seconds` with the intake running, and stop the intake when the drive ends.

### A.3 Turn around and wait

- Turn around (`TURN_AROUND_SECONDS`) and wait `seconds` for a partner robot to get clear, both at once. Finish when **both** are done.

### A.4 Two piece

Build it from your other routines:

1. eject the preload;
2. turn around and wait 2 s;
3. drive and intake for 2 s;
4. turn around;
5. drive back for 2 s;
6. eject.

### A.5 The chooser

- A `SendableChooser` with "Do nothing", "Score and leave" and "Two piece", put on the dashboard as `Auto`. Make "Do nothing" the default (`commands2.cmd.none()`). Why is that the safe default?

### A.6 The end of the period

- Return the chosen routine so it can't run past `AUTO_PERIOD_SECONDS`, even if a step never ends.

## Show it

1. `python -m robotpy test` passes.
2. Run `python -m robotpy sim`, pick each routine on the `Auto` chooser, and run it in Autonomous. Watch `Drivetrain/Output` and `Intake/Output`.
3. On greenbot, with a mentor and space to drive: time a 180 degree turn at `AUTO_SPEED` and set `TURN_AROUND_SECONDS`. Then run both routines. Run Two piece twice, once on a full battery and once on a tired one, and compare where it ends up.

Then a mentor or programming lead asks you a few questions about how your code works.

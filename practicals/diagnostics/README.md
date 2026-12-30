# Diagnostics practical

- Skill: Dashboards and diagnostics (`prog-driver-station`)
- You need: the Cone drill (steps 1 and 2)
- Hardware: labbot with its power distribution, a battery or two, and a motor to load it ([LABBOT.md](../LABBOT.md))
- How to run it: [../README.md](../README.md)

## Overview

Most robot problems at an event are power problems: a tired battery, a motor stalled against something, a loose wire. A drive team that can see the robot's health on the dashboard swaps a battery before the match instead of losing it. When something does go wrong, the logs say what happened.

This practical has two halves:

1. **Health on the dashboard** (D.1 to D.5): battery voltage, current draw, warnings, and a log of every run.
2. **Read a log**: find out why a robot browned out or lost communication, from one of our own logs. This half isn't ready yet: see [below](#read-a-log-coming).

The code is in [subsystems/health.py](challenge/subsystems/health.py) and [robot.py](challenge/robot.py). The wiring and limits are in [constants.py](challenge/constants.py).

## Steps

### D.1 Battery voltage ([health.py](challenge/subsystems/health.py))

- Return the voltage the robot controller measures at its power input: `wpilib.RobotController.getBatteryVoltage()`.

A full battery reads about 12.5 to 13 V at rest. Under load it dips, and when the robot controller sees about 6.8 V it browns out: it cuts motor power to protect itself.

### D.2 A low battery, without false alarms ([health.py](challenge/subsystems/health.py))

A motor starting pulls the voltage down for a moment. That's normal. A battery that stays under `LOW_BATTERY_VOLTS` is tired.

- In `__init__`, create a `wpimath.filter.Debouncer` that turns `True` only after its input has been `True` for `LOW_BATTERY_SECONDS` (`DebounceType.kRising`).
- In `periodic()`, feed it "is the voltage under `LOW_BATTERY_VOLTS`?" each loop, and keep its answer in `self.low`.

### D.3 Who's drawing the current? ([health.py](challenge/subsystems/health.py))

Every motor controller and device gets its power from a channel on the power distribution (a REV PDH or a CTRE PDP), and it measures each channel's current.

- Return the channel drawing the most current, and its amps. `self.power.getAllCurrents()` gives every channel's.

### D.4 The dashboard and alerts ([health.py](challenge/subsystems/health.py))

Publish these with `wpilib.SmartDashboard`:

| Key | Type | Value |
|---|---|---|
| `Health/Battery (V)` | number | the battery voltage |
| `Health/Total current (A)` | number | `self.total_current()` |
| `Health/Busiest channel` | string | the channel and amps, like `4: 30.0 A` |

Then turn each alert on or off with `.set()`: `self.low_battery_alert` from `self.low`, and `self.brownout_alert` from `wpilib.RobotController.isBrownedOut()`. Alerts show up on dashboards like Elastic as warnings the drive team can't miss.

### D.5 Record a log ([robot.py](challenge/robot.py))

- In `start_logging()`, start WPILib's data log (`wpilib.DataLogManager.start()`), and add the Driver Station's data to it (`wpilib.DriverStation.startDataLog(wpilib.DataLogManager.getLog())`).

The robot then writes a `.wpilog` file for every run, with everything on NetworkTables (your dashboard values included) and the Driver Station's state. `robotInit` only starts it on the real robot.

## Show it

1. `python -m robotpy test` passes.
2. Run `python -m robotpy sim`. The simulator's **Other Devices** and **RoboRIO** panels let you set the battery voltage and the channel currents. Show the dashboard values, and the low battery alert turning on only once the voltage stays low.
3. Deploy to labbot. Show the real battery voltage, and the current climbing on the motor's channel when the motor runs. If you have a tired battery, show the alert.
4. Download the robot's log (the Driver Station's log viewer, or the `.wpilog` with AdvantageScope) and show the battery voltage over the run.

Then a mentor or programming lead asks you a few questions.

## Read a log (coming)

The second half uses a real Driver Station log from one of the team's matches where the robot browned out or lost communication. You'll open it in the Driver Station Log Viewer, find what happened and when, and explain the cause.

The team is collecting those logs now. Your D.5 logging helps: save the logs from scrimmages and competitions, and keep the ones where something went wrong.

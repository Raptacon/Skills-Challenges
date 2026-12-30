# Labbot

Labbot is the team's proof-of-concept board: a robot controller, power, and whatever sensors, motors and LEDs we're trying out, mounted on plywood. It's where new hardware gets tried before it goes on a robot, so it can carry anything a practical needs.

The practicals run on labbot after the simulator, so every skill gets shown on real hardware. Labbot doesn't drive. A practical that has to move a robot around runs on greenbot (or another chassis) instead.

Labbot has a roboRIO. Systemcore is FRC's new robot controller; when labbot moves to it, recheck each practical's deploy and wiring.

## Wiring

Programming and electronics wire up a practical's hardware together: electronics knows the wiring and power, and programming knows what the code expects. Wire it to the table below, so the code and the board agree. Setting device IDs (CAN IDs in Phoenix Tuner X or REV Hardware Client) is part of the practical: the student does it with a mentor and labels each device with its ID and firmware version on the label maker. On a competition robot the IDs live in the CAD; for labbot, this table is the source.

| Practical | Where | Hardware | Wiring (matches `constants.py`) |
|---|---|---|---|
| Sensors | labbot | an IR breakbeam (emitter and receiver) | receiver on DIO 0 |
| Sensors | labbot | a REV Through Bore encoder on a 6 in wheel, turned by hand | A on DIO 1, B on DIO 2 |
| Motors | labbot | two TalonFX motors (Kraken X60 or Falcon 500), mounted facing each other, nothing attached or a light load | CAN 10 (leader) and 11 (follower) on the roboRIO's CAN bus, set by the student (M.0) |
| Commands | greenbot | the West Coast drive: four TalonFX motors | CAN 20 and 21 (left leader and follower), 30 and 31 (right), set by programming and labelled |
| Controls | greenbot | the same drive, and two Xbox controllers | driver on Driver Station port 0, operator on port 1 |
| Autonomous | greenbot | the same drive, and a TalonFX standing in for an intake (clamped on, with a roller or nothing attached) | CAN 40, set by the student and labelled |
| State machines | labbot | the Sensors breakbeam, a TalonFX roller, and an addressable LED strip (WS2812, 20 LEDs) on its own 5 V supply | receiver on DIO 0; TalonFX on CAN 40, set by the student and labelled; strip data on PWM 0 |
| State machines | labbot | an Xbox controller | Driver Station port 0 |
| Diagnostics | labbot | its power distribution (REV PDH or CTRE PDP), a good and a tired battery, and a motor to load it (the Motors TalonFX) | PDH on CAN 1, or a PDP on CAN 0 (`POWER_DISTRIBUTION_TYPE`); know which channel each device is on |
| Distance and angle | greenbot | the same drive (its TalonFX encoders), and a NavX | NavX on I2C or the MXP port (`NAVX_CONNECTION`); gear ratio, wheel and track width in `constants.py`, measured on the robot |
| Odometry | greenbot | the same as Distance and angle, and a marked start spot on the floor | the spot's x, y and heading in `constants.py` |
| Path following | greenbot | the same, a lot of floor space, and a laptop with the PathPlanner app | greenbot's mass, gearing, wheels, track width and top speed in `deploy/pathplanner/settings.json`, measured on the robot |

When a practical's `constants.py` changes, change this table to match.

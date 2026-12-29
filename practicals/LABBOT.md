# Labbot

Labbot is the team's proof-of-concept board: a robot controller, power, and whatever sensors, motors and LEDs we're trying out, mounted on plywood. It's where new hardware gets tried before it goes on a robot, so it can carry anything a practical needs.

The practicals run on labbot after the simulator, so every skill gets shown on real hardware. Labbot doesn't drive. A practical that has to move a robot around runs on greenbot (or another chassis) instead.

Labbot has a roboRIO. Systemcore is FRC's new robot controller; when labbot moves to it, recheck each practical's deploy and wiring.

## Wiring

Programming and electronics wire up a practical's hardware together: electronics knows the wiring and power, and programming knows what the code expects. Wire it to the table below, so the code and the board agree.

| Practical | Where | Hardware | Wiring (matches `constants.py`) |
|---|---|---|---|
| Sensors | labbot | an IR breakbeam (emitter and receiver) | receiver on DIO 0 |
| Sensors | labbot | a REV Through Bore encoder on a 6 in wheel, turned by hand | A on DIO 1, B on DIO 2 |

When a practical's `constants.py` changes, change this table to match.

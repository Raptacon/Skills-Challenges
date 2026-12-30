# Practicals

The Journeyman and Expert programming skills on the [skill tree](https://skills.raptacon.com) pass on a practical. A programming mentor signs it off (a programming lead can too, at Journeyman) when:

1. `python -m robotpy test` passes in your `challenge` folder,
2. you show it working in the simulator, then on real hardware - labbot, or greenbot when it has to drive - and
3. you answer a few questions about how it works.

| Practical | Skill |
|---|---|
| [Sensors](sensors/) | Sensor programming |
| [Motors](motors/) | Motor programming |
| [Commands](commands/) | Commands v2 |
| [Controls](controls/) | Controls mapping |
| [Autonomous](autonomous/) | Autonomous routines |
| [State machines](state_machines/) | State machines |
| [Testing](testing/) | Testing |
| [Diagnostics](diagnostics/) | Dashboards and diagnostics (reading a log: coming) |
| [Distance and angle](distance_angle/) | Autonomous by distance and angle (Expert) |
| [Odometry](odometry/) | Odometry (Expert) |
| [Path following](paths/) | Path following (Expert) |

[LABBOT.md](LABBOT.md) lists what each practical needs on labbot.

Each practical has:

- `README.md` - what to build, step by step
- `challenge/` - the code you work in. Look for `FOR YOU (<step>)`.
- `solution/` - a working answer and the mentor's questions. Don't open it until you're signed off.

## Running a practical

The practicals use RobotPy 2026. From the practical's `challenge` folder:

```
python -m pip install robotpy      # once
python -m robotpy sync             # installs what pyproject.toml lists
python -m robotpy test             # the checks
python -m robotpy sim              # the simulator, with the dashboard
```

A failing check names the step it's waiting on.

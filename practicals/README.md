# Practicals

Each Journeyman programming skill on the [skill tree](https://skills.raptacon.com) passes on a practical. A mentor or programming lead signs it off when:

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

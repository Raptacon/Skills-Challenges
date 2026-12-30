# Path following practical

- Skill: Path following (`prog-auto-paths`)
- You need: Odometry
- Hardware: greenbot, with its NavX ([LABBOT.md](../LABBOT.md)), and a laptop with the [PathPlanner](https://pathplanner.dev/home.html) app
- How to run it: [../README.md](../README.md)

## Overview

With odometry, the robot knows where it is. Path following uses that to drive a smooth curve to a place, instead of turning and driving in straight lines. You draw the path in the PathPlanner app. PathPlannerLib works out a speed for every point along it, and a controller steers the robot back onto the path whenever it drifts off.

The project is set up for PathPlanner: [deploy/pathplanner/settings.json](challenge/deploy/pathplanner/settings.json) describes greenbot (mass, gearing, wheels, top speed), and there's an example path in `deploy/pathplanner/paths`. Open the `challenge` folder as a project in the PathPlanner app to see and edit them. The drivetrain has odometry, `get_left_speed()` and `get_right_speed()`.

Read [PathPlanner: Getting started](https://pathplanner.dev/home.html), [Build an auto](https://pathplanner.dev/pplib-build-an-auto.html) and [Follow a single path](https://pathplanner.dev/pplib-follow-a-single-path.html).

## Steps

### P.1 How fast it's going ([drivetrain.py](challenge/subsystems/drivetrain.py))

PathPlanner thinks in `ChassisSpeeds`: forward speed (`vx`, m/s) and turn rate (`omega`, rad/s, counter-clockwise positive), from the robot's own point of view.

- In `get_speeds()`, turn the two sides' speeds into `ChassisSpeeds` with `self.kinematics`.

### P.2 Drive at a speed ([drivetrain.py](challenge/subsystems/drivetrain.py))

- In `drive_speeds(speeds, feedforwards)`, turn `ChassisSpeeds` into each side's speed with `self.kinematics`. Then turn each speed into an output: `constants.DRIVE_KV` volts holds 1 m/s, and full output is 12 V. You can ignore `feedforwards`.

### P.3 Configure PathPlanner ([paths.py](challenge/paths.py))

- In `configure()`, call `AutoBuilder.configure` with:
  - the drivetrain's pose, reset, speeds and drive-by-speed;
  - a `PPLTVController(0.02)`, the controller for a differential drive;
  - `RobotConfig.fromGUISettings()`;
  - `on_red_alliance`;
  - the drivetrain.

### P.4 Red or blue ([paths.py](challenge/paths.py))

Paths are drawn from the blue side of the field. On red, PathPlanner mirrors them.

- `on_red_alliance()` returns True when the Driver Station says the robot is red.

### P.5 Follow a path ([paths.py](challenge/paths.py))

- `follow(drivetrain, name)` loads the path file, then returns a command that:
  - resets odometry to the path's start (`getStartingDifferentialPose()`), from the mirrored path on red;
  - then follows the path (`AutoBuilder.followPath`).
- Why reset at the start? What happens on a real field if the robot is on red but odometry thinks it's at the blue start?

### P.6 Your own path (the PathPlanner app)

- Draw a path called **Practical**. It starts at the example's start, (2, 4) facing along the field. It goes out round an imaginary cone with at least three waypoints, and ends facing back the way it came (180 degrees). Save it, so it's in `deploy/pathplanner/paths`.

## Show it

1. `python -m robotpy test` passes. The checks follow the paths on a full and a tired battery, and on the red alliance.
2. Run `python -m robotpy sim`, open **NetworkTables > SmartDashboard > Field**, and run both paths from the `Auto` chooser. Switch the simulated Driver Station to red and run them again.
3. On greenbot, with a mentor and a lot of space:
   - Measure the top speed and check `settings.json` (`maxDriveSpeed`, `driveGearing`, `driveWheelRadius`, `robotTrackwidth`, `robotMass`).
   - Shrink the Practical path to fit the space if you need to.
   - Run it from a marked start, and measure where it ends.

Then a programming mentor asks you a few questions about how your code works.

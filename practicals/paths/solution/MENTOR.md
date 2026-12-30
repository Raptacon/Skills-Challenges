# Path following practical - for the mentor

Sign `prog-auto-paths` off when the student's `python -m robotpy test` passes, they show it in the sim (blue and red) and then on greenbot, and they can answer two or three of these in their own words.

## On greenbot

- Start with slow constraints in the path (lower max velocity and acceleration), and plenty of space.
- The robot follows the curve smoothly, and ends near the path's end. Ask how far off it was.
- They checked `settings.json` against the robot, especially `maxDriveSpeed`.

## Questions

1. **Why does `settings.json` need the real top speed?**
   PathPlanner works out the robot's friction from the current the motors draw at that speed. Set too low, it thinks the friction uses up all the motor's torque and plans a path the robot can't move along. Set too high, it plans speeds the robot can't reach. Measure it.

2. **What does the LTV controller do?**
   The path says where the robot should be, and how fast, at each moment. The controller compares that with odometry and adjusts the speeds to steer back onto the path. That's why it still works on a tired battery.

3. **Why reset odometry to the path's start, and why the mirrored start on red?**
   The path is planned from a pose on the field. If odometry thinks the robot is somewhere else, the controller "corrects" by driving to where the path is, maybe across the field. On red, the robot really is on the red side, so the start has to be mirrored too.

4. **What does `DRIVE_KV` do, and how would you find greenbot's?**
   It's the volts that hold each metre per second. That's the feedforward: most of the output comes from it, and the controller only corrects the rest. SysId measures it on the real robot.

5. **What can go wrong between the sim and the robot?**
   Wheel slip, a different top speed or mass, odometry drift, and the robot not being placed exactly at the start. Vision helps with that last one: it can reset odometry from what the robot sees.

6. **How do paths turn into a full auto?**
   PathPlanner autos chain paths with named commands (intake, shoot) at event markers along the way. That's how the competition robot's autos are built.

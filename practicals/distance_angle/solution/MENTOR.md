# Distance and angle practical - for the mentor

Sign `prog-auto-closed-loop` off when the student's `python -m robotpy test` passes, they show it in the sim and then on greenbot, and they can answer two or three of these in their own words.

## On greenbot

- A 2 m drive measures 2 m on the tape, within a few centimetres. If it's off by a constant factor, the gear ratio or wheel diameter is wrong. Ask them which, and how they'd find out.
- A 90 degree turn is 90 degrees, and turning past 180 goes the short way.
- The square ends near the start on a full and on a tired battery. Compare with their timed autos.
- If they tuned the gains, they can say what they changed and why.

## Questions

1. **Why does the tired battery matter for the timed auto and not for this one?**
   The timed auto sets an output for a time. A lower voltage gives less speed, so less distance. This one keeps going until the encoders say it's there, so the battery only changes how long it takes.

2. **Why set the setpoint when the command starts, not when it's made?**
   The command is built once, at robot start. A second drive in a routine starts where the first one ended, so the target has to come from where the robot is at that moment.

3. **What are the two tolerances for?**
   The position tolerance says close enough. The speed tolerance says nearly stopped, so the command doesn't end while the robot is rolling through the target and then overshoots.

4. **What does `enableContinuousInput(-180, 180)` do?**
   It tells the controller that -180 and 180 are the same direction, so the error from 170 to -170 is 20 degrees, not 340. Without it the robot spins almost all the way round.

5. **Why does a robot pull to one side, and how does the heading hold fix it?**
   The two sides never match exactly: motors, gearboxes, carpet, a bent wheel. The heading controller sees the drift on the gyro and speeds one side up and slows the other.

6. **What's still wrong with driving like this, and what comes next?**
   Each step only knows its own distance and angle, so errors add up over a long routine, and the robot doesn't know where it is on the field. Odometry tracks the position the whole time. That's the next skill.

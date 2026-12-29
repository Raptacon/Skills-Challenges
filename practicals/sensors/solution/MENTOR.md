# Sensors practical - for the mentor

Sign `prog-sensors` off when the student's `python -m robotpy test` passes, they show it in the sim and then on labbot, and they can answer two or three of these in their own words.

## On labbot

- One full turn of the wheel by hand reads about 18.85 in. If it reads negative, the encoder's A and B are swapped or it needs `setReverseDirection(True)`: ask the student which.
- One pass of a hand through the beam counts once.

## Questions

1. **Why does `is_beam_broken()` return `not self.breakbeam.get()`?**
   The receiver's output is on while it sees the emitter, so the DIO reads True when the beam is clear. Reading the sensor's datasheet or testing it beats guessing.

2. **Why count on the change from clear to broken, and not every time the beam is broken?**
   `periodic()` runs 50 times a second and a piece sits in the beam for many loops. Counting every loop counts one piece dozens of times. Remembering last loop's value (`was_broken`) finds the edge.

3. **How does 2048 counts become inches? What changes for a 4 inch wheel?**
   One turn is the wheel's circumference, pi x diameter, so each count is pi x 6 / 2048 inches. For a 4 inch wheel, change the diameter. A gearbox between the encoder and the wheel also changes it.

4. **Why did the trigger only reset the distance while the robot was enabled?**
   Commands don't run while the robot is disabled unless they're marked `ignoringDisable(True)`. That's a safety default.

5. **The robot reboots in the middle of a match. What happens to the distance and the piece count?**
   Both start from zero: the encoder count and the Python variables live in memory. Anything that has to survive a reboot needs an absolute sensor or saved state.

6. **(Gyros) How would you know which way the robot is facing, and what goes wrong over a long match?**
   A gyro (the NavX on greenbot) gives the heading. It drifts over time, so teams reset it at the start of the match and correct it with vision when they can.

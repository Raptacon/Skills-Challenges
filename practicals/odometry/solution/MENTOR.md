# Odometry practical - for the mentor

Sign `prog-auto-odometry` off when the student's `python -m robotpy test` passes, they show it in the sim and then on greenbot, and they can answer two or three of these in their own words.

## On greenbot

- The dashboard's field shows the robot moving the way it really moves.
- Wander, then go back ends near the start mark. Ask how far off it was, and why.
- Pushed sideways by hand, odometry doesn't notice. That's question 4.

## Questions

1. **What does odometry use, and what does it work out?**
   How far each side has moved since the last loop, and the gyro's heading. From those it works out how the robot moved, adds that up, and keeps an x, y and heading on the field.

2. **Why doesn't `reset_pose` zero the encoders and gyro?**
   Odometry remembers their readings at the reset and counts from there. Zeroing them as well means other code that reads them (like the drive commands) sees a jump, and if the reset uses zero while the encoders aren't at zero, the next update sees a sudden move that never happened.

3. **Why does `go_to` need a `DeferredCommand`?**
   The command is built when the robot starts, but the turn and distance depend on where the robot is when it runs. A deferred command builds the real one each time it starts.

4. **What can't odometry know about?**
   Anything the wheels don't see: wheel slip, being pushed by another robot, bumps, and the robot being placed slightly off the mark. The errors add up through a match. Vision (AprilTags) corrects it by seeing where the robot really is.

5. **Why use the gyro for the heading instead of the difference between the two sides?**
   The encoders' difference gives a heading too, but wheel slip in turns makes it drift fast. The gyro measures the turn directly.

6. **What does path following add?**
   With a pose, the robot can follow a smooth path to a place instead of turning and driving in straight lines, correcting along the way. That's the next skill.

# Autonomous practical - for the mentor

Sign `prog-autonomous` off when the student's `python -m robotpy test` passes, they show it in the sim and then on greenbot, and they can answer two or three of these in their own words.

## On greenbot

- With nothing picked, autonomous doesn't move the robot.
- They measured `TURN_AROUND_SECONDS` on greenbot, and the turns are about 180 degrees.
- Two piece runs in order, and the intake only runs while driving to the second piece.
- The full and tired battery runs end in different places. That's the point of question 5.

## Questions

1. **What's the difference between `parallel`, `race` and `deadlineFor`?**
   All three run commands together. `parallel` ends when all of them end, `race` when any one ends, and a deadline when one named command ends. The intake runs forever, so with `parallel` the routine would never finish.

2. **Why is "Do nothing" the default?**
   If the drive team forgets to pick, or the dashboard doesn't connect, the robot sits still instead of running a routine meant for another starting position. A robot that crosses the field unexpectedly can foul, or hit a partner.

3. **What does the timeout on the whole auto protect against?**
   A step that never ends, like a forgotten deadline or a wait that never comes true, would keep driving into teleop. `teleopInit` cancels the auto too, but the timeout keeps the routine inside the period even when something else goes wrong.

4. **Why build Two piece from smaller routines?**
   Each piece is tested on its own and reused. A change to "drive and intake" fixes it everywhere, and the routine reads like the strategy it carries out.

5. **Why did Two piece end up somewhere different on a tired battery?**
   It's open-loop. The same time at the same output gives less speed on a lower voltage, and wheels slip differently on carpet. Measuring distance with encoders and angle with the gyro fixes it. That's the next autonomous skill, Autonomous by distance and angle.

6. **How do you choose an auto period length?**
   From the game manual: it changes by season (20 s in 2026 REBUILT). Check it every kickoff.

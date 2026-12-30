# Controls practical - for the mentor

Sign `prog-controls-mapping` off when the student's `python -m robotpy test` passes, they show it in the sim and then on greenbot, and they can answer two or three of these in their own words.

## On greenbot

- Right stick right turns the robot right, in arcade.
- Y switches to tank and back. The dashboard's `Drivetrain/Command` shows Arcade, Tank or Precision.
- Precision mode is noticeably easier to line up with.
- The operator's D-pad nudges, and the driver's D-pad does nothing.

## Questions

1. **Why does the turn need flipping?**
   WPILib follows the maths convention: positive rotation is counter-clockwise, which is a left turn. A driver expects stick right to turn right, so the code negates the turn. If it's wrong, the robot steers backwards.

2. **What does squaring the inputs do, and what does it do to precision mode?**
   Squaring makes half stick a quarter speed, so small movements are gentler and full stick is still full speed. Precision mode scales the stick first and then squares it, so full stick in precision is 0.4 x 0.4 = 0.16. Ask whether that's what the driver wants, or whether the scaling should come after the squaring.

3. **`toggleOnTrue` versus `onTrue` for the tank/arcade switch?**
   `onTrue` would start tank drive and never let go, because tank drive never ends by itself. `toggleOnTrue` starts it on one press and cancels it on the next, and then the default command (arcade) comes back.

4. **Why do driver and operator have separate controllers?**
   The driver keeps both hands on driving. The operator runs mechanisms and small adjustments without fighting the driver for buttons. And it's clear who pressed what.

5. **What happens if the operator nudges while the driver is in precision mode?**
   Both commands need the drivetrain. The nudge interrupts precision. When it ends, precision only comes back if the trigger is pressed again, because `whileTrue` starts on the change. Have them try it on the sim.

6. **How would you let the drive team choose their own mapping without changing code?**
   Read the mapping from a file or the dashboard, as the team's robot code does with its controller config, so a different driver can pick their layout.

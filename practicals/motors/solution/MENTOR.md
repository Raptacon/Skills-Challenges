# Motors practical - for the mentor

Sign `prog-motors` off when the student's `python -m robotpy test` passes, they show it in the sim and then on labbot, and they can answer two or three of these in their own words.

## On labbot

- The student set the CAN IDs in Phoenix Tuner X (M.0), and both motors show up with those IDs. Each motor's label shows its ID and firmware version, matching Tuner X.
- A and B move the leader 5 turns and back, and it stops there without bouncing.
- The follower turns the opposite way to the leader. If it fights the leader instead, the alignment is wrong. Stop the robot first!
- Disabled, the motor is hard to turn by hand in brake and turns freely in coast.
- Settings saved to a motor's flash stay there through a power cycle, so a setting the code forgot can still look right on this motor. Ask: what happens when someone swaps in a new motor? If it isn't in the code, the new motor won't get it. The simulator starts every motor fresh, so the tests catch a missing setting.

## Questions

0. **Why does every CAN device need its own ID, and what happens with two at the same one?**
   The roboRIO addresses each device by ID. Two TalonFX motors on the same ID both answer to the same commands and their status messages collide, so the code can't tell them apart and Tuner X shows conflicts.

   Follow-up: **where does a robot's list of IDs live?** In the CAD, where programming supplies the IDs and design puts them on the model. The code's constants and the labels on the motors match it.

1. **Why a current limit? What happens without one?**
   A stalled or jammed motor draws far more current than it needs. That heats the motor, trips breakers and browns out the robot. The limit caps the torque. In the tests, a stalled motor at half output only reached a fraction of it, because the limit held it back.

2. **Why make the follower a `Follower` instead of sending both motors the same request?**
   The follower copies the leader's output every update, so it can't get out of step, and the code only commands one motor. Sending both the same request works until someone changes one call and not the other.

3. **When would you use brake mode, and when coast?**
   Brake holds a mechanism in place when it's stopped, like an arm or an elevator, or a drivetrain on a ramp. Coast lets it roll, which is easier on the gearbox and lets people push the robot around when it's disabled.

4. **`set_brake()` changes only the neutral mode. What goes wrong if it applies a fresh `MotorOutputConfigs`?**
   Applying a config group resets everything in that group to defaults. The inversion would quietly flip back, and the mechanism would run backwards.

5. **What do kP and kD do in position control?**
   kP pushes harder the further the motor is from the target. kD pushes against speed, so the motor slows as it gets close instead of overshooting.

6. **Why does `at_position()` also check that the motor is nearly stopped?**
   A motor can be at the target while still moving fast, on its way past. A command that ends then lets the mechanism overshoot.

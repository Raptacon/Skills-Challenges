# Commands practical - for the mentor

Sign `prog-commands-v2` off when the student's `python -m robotpy test` passes, they show it in the sim and then on greenbot, and they can answer two or three of these in their own words.

## On greenbot

- On blocks first: sticks forward turn both sides forward, and slow mode halves the speed.
- On the floor: both autos from the chooser. The square is roughly a square (it's timed, so it won't be exact).
- B in the middle of an auto stops the robot, and the sticks work again afterwards.

## Questions

1. **What does a subsystem's requirement do? What happens when B's stop command is scheduled while an auto is driving?**
   A subsystem can only run one command at a time. Scheduling a command that requires the drivetrain interrupts whatever command has it. `stop_command()` requires the drivetrain, so it interrupts the auto. A plain `InstantCommand(drivetrain.stop)` requires nothing, so the auto keeps running and drives again on the next loop.

2. **Why does `tank_drive_command` take functions (suppliers) and not numbers?**
   A command is built once, when the robot starts. A number would be the stick's value at that moment. A function is called every loop, so it reads the stick each time.

3. **What's a default command, and when does it run?**
   The command a subsystem runs when no other command requires it. Here that's tank drive, so the sticks work whenever nothing else is driving. It comes back by itself after slow mode or an auto ends.

4. **`whileTrue` versus `onTrue`: which is slow mode, and why?**
   `whileTrue` runs the command while the button is held and cancels it on release. `onTrue` starts it on the press and lets it run until it ends by itself. Slow mode should stop when you let go.

5. **How is `square_auto` easier to change than the old `autonomousPeriodic`?**
   Each side is a named command, and the sequence reads in order. Changing a time, or adding a step, doesn't mean redoing the timer arithmetic. The same commands are reused in teleop, in other autos and in the tests.

6. **What would make the square exact?**
   Drive by distance (encoders) and turn by angle (the gyro), not by time. That's the Autonomous practical.

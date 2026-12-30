# State machines practical - for the mentor

Sign `prog-state-machines` off when the student's `python -m robotpy test` passes, they show it in the sim and then on labbot, and they can answer two or three of these in their own words.

## On labbot

- Hold A: the roller pulls in and the strip turns yellow. Break the beam: the roller stops and the strip turns green.
- Press B: the roller pushes out (purple) until the beam clears, a moment more, then blue.
- Hold A with nothing coming: back to blue after 3 seconds.
- Pull the piece out by hand while it's green: straight to blue.
- Disable with the roller running: it stops. Enable with a piece already in: it starts green.
- If the roller spins the wrong way, that's the motor's inversion (Motors practical), not the state machine.

## Questions

1. **Draw the state machine from memory. What are the states, and what moves it from one to the next?**
   Four states, each with its actions and exits, as in the README's table. A good answer names every exit, including the timeout and the piece falling out.

2. **Why is there a timeout on `INTAKING`?**
   Without it, a missed piece leaves the intake running and the LEDs yellow forever, and the operator has to know to let go. Every state that waits for the world should have a way out.

3. **Why does `start()` look at the beam instead of always starting `EMPTY`?**
   The robot can be enabled (or reboot in a match) with a piece already in. Starting from what the sensors say keeps the machine honest: the state describes the robot, not what the code last remembered.

4. **What does the race do, and what happens to the intake when an exit wins?**
   All the commands in a race start together, and the first to finish ends the others. The actions never finish, so an exit always wins. The intake's `run_command` is interrupted, which stops the motor, and the next state starts the same loop.

5. **Why do the LEDs matter on a competition robot?**
   The drivers can't see inside the robot from the driver station. The color tells them at a glance whether they have a piece, so they don't drive to the source with one already in.

6. **How would you add a state, for example `FEEDING` a shooter that has to spin up first?**
   Add it to the enum, write its command (actions, and an exit for "shooter at speed"), and change the exit that leads into it. The other states don't change. That's why each state is its own command.

7. **(Compare) The older `state_machines` challenge used `StatefulAutonomous`. What's different with commands?**
   Commands carry their requirements, so nothing else can drive the intake or the LEDs while the machine runs, and they stop cleanly when interrupted or disabled. They also mix with the rest of the robot's commands and triggers.

# Diagnostics practical - for the mentor

The log-reading half isn't written yet: it needs a real Driver Station log from one of our matches with a brownout or lost communication. Until then, sign `prog-driver-station` off on the first half: the student's `python -m robotpy test` passes, they show it in the sim and on labbot, they download a log and show the battery voltage in it, and they can answer two or three of these in their own words.

## On labbot

- The battery voltage matches a battery tester (or the Driver Station's reading) within a few tenths of a volt.
- Running a motor raises the current on its channel. Ask the student which channel the motor is on, and check it against the wiring.
- The simulator can't fake a brownout, so `isBrownedOut()` is only checked here. Don't force one; ask the student what would trip it.

## Questions

1. **Why debounce the low battery warning?**
   A motor starting can pull a good battery under 11.5 V for a moment. Warning on every dip trains the drive team to ignore the warning. Only a sag that lasts means a tired battery.

2. **What is a brownout, and what does the robot do?**
   When the robot controller's input drops to about 6.8 V, it cuts motor outputs so it keeps enough power to stay alive. The robot goes limp for a moment and comes back. The usual causes are a tired battery, a stalled motor, or too many motors pulling hard at once.

3. **The busiest channel reads 60 A with the robot sitting still. What do you check?**
   Something is stalled or fighting: a mechanism against its hard stop, a brake fighting a motor, a jam. Find the device on that channel from the wiring, and stop it before it heats up.

4. **The voltage is fine, but the robot keeps losing communication. Where do you look?**
   Not power to the motors: the radio and its power, the Ethernet cables, the robot controller's own power, and the Driver Station's log for when the drops happen (for example, on every hard hit).

5. **What's in the log your code records, and why record every run?**
   Everything on NetworkTables (the dashboard values), plus the Driver Station's enabled state, mode and joysticks. Problems at events happen once and don't repeat on demand. The log is how you find out afterwards.

6. **What would you add to the dashboard for the drive team, and what would you leave off?**
   Only what they'd act on in the seconds they have: has a piece, battery low, mechanism ready. Everything else belongs in the log for the pit.

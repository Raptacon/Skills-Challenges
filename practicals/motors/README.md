# Motors practical

- Skill: Motor programming (`prog-motors`)
- You need: the Cone drill (steps 1 and 2)
- Hardware: labbot with two TalonFX motors ([LABBOT.md](../LABBOT.md))
- How to run it: [../README.md](../README.md)

## Overview

Two TalonFX motors (Krakens or Falcons) are mounted on labbot. One is the leader, which your code controls. The other is a follower: it copies the leader, and it's mounted facing the leader, so it spins the opposite way. Mechanisms like this are everywhere on a robot: two motors on an elevator, a shooter or an arm.

You'll configure the leader the way a real mechanism needs (direction, brake or coast, a current limit, and position control), then drive it by speed and by position.

The code is in [subsystems/motors.py](challenge/subsystems/motors.py). The CAN IDs and numbers are in [constants.py](challenge/constants.py). The TalonFX uses CTRE's Phoenix 6 library: see [Phoenix 6 docs](https://v6.docs.ctr-electronics.com/en/stable/) for the API.

## Steps

### M.0 Set the CAN IDs (on labbot)

Every device on the CAN bus needs its own ID, so the code can talk to each one. A new TalonFX ships as ID 0, so two new motors would both answer as 0.

On a competition robot, the IDs are part of the robot's CAD. Programming picks them, design puts them on the model, and the code's constants match the model. For labbot, the IDs are in the [LABBOT.md](../LABBOT.md) table.

With a mentor, plug a laptop into labbot's roboRIO and open [Phoenix Tuner X](https://v6.docs.ctr-electronics.com/en/stable/docs/tuner/index.html):

1. Find the two TalonFX motors in the device list. Use **Blink** to tell which is which.
2. Set the leader's ID to `constants.LEADER_CAN_ID` (10) and the follower's to `constants.FOLLOWER_CAN_ID` (11).
3. Update the firmware if Tuner X says it's out of date.
4. Print a label for each motor on the label maker, with its CAN ID and firmware version, and stick it where it can be read on the board.

If labbot's motors already have other IDs that something else uses, pick free ones and change `constants.py` and [LABBOT.md](../LABBOT.md) to match. On a robot, change the CAD too.

You can do M.1 to M.7 in the simulator before or after this step.

### M.1 The motors ([motors.py](challenge/subsystems/motors.py))

- Create a `hardware.TalonFX` for the leader and one for the follower, using the CAN IDs in `constants.py`.

### M.2 Configure the leader ([motors.py](challenge/subsystems/motors.py))

Phoenix 6 sets everything through one configuration object, `configs.TalonFXConfiguration()`. Fill it in, then apply it with `self.leader.configurator.apply(config)`.

- Count clockwise as positive (`motor_output.inverted`).
- Brake when stopped (`motor_output.neutral_mode`).
- Limit the stator current to `constants.CURRENT_LIMIT_A`, and turn the limit on (`current_limits`).
- Set slot 0's `k_p` and `k_d` from `constants.py`. These are for M.5.

### M.3 The follower ([motors.py](challenge/subsystems/motors.py))

- Make the follower follow the leader with a `controls.Follower` request. Use `constants.FOLLOWER_OPPOSED` to choose its `signals.MotorAlignmentValue`.

### M.4 Spin ([motors.py](challenge/subsystems/motors.py))

- In `spin(speed)`, run the leader at `speed` (-1 to 1) with a `controls.DutyCycleOut` request.

### M.5 Move to a position ([motors.py](challenge/subsystems/motors.py))

- In `move_to(rotations)`, send a `controls.PositionVoltage` request. The motor uses slot 0's gains from M.2 to get there.

### M.6 Brake or coast ([motors.py](challenge/subsystems/motors.py))

- In `set_brake(brake)`, switch between brake and coast. Don't undo the rest of M.2's configuration.

### M.7 A command ([motors.py](challenge/subsystems/motors.py))

- Return a command from `move_to_command(rotations)` that moves the motor to `rotations` and ends when it gets there. `at_position()` is written for you. The subsystem's `run()` and a command's `until()` help.

`robot.py` already binds A and B on the controller to `move_to_command(0)` and `move_to_command(5)`.

## Show it

1. `python -m robotpy test` passes. A few checks take a second or two: the simulated motor runs in real time.
2. Run `python -m robotpy sim`. Enable Teleop, map a controller (or the keyboard) to joystick 0, and press A and B. Watch `Motors/Position (rot)` on the dashboard.
3. Deploy to labbot. Press A and B: the leader moves 5 turns and back, and the follower turns the other way. Then show a mentor that brake and coast feel different when you turn the motor by hand while it's disabled.

Then a mentor or programming lead asks you a few questions about how your code works.

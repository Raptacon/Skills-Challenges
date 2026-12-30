"""
Checks for the commands practical. The simulated Driver Station is enabled, and
the simulated Xbox controller moves the sticks and presses buttons. The robot's
clock is paused and stepped 20 ms at a time, so timed commands run instantly.
The checks read what the drivetrain was last told to do (`drivetrain.output`).
"""
import commands2
import commands2.button
import pytest
from phoenix6 import signals
from wpilib.simulation import DriverStationSim, XboxControllerSim, pauseTiming, resumeTiming, stepTiming

import robot
from subsystems.drivetrain import Drivetrain


def enable(on=True, auto=False):
    DriverStationSim.setDsAttached(True)
    DriverStationSim.setAutonomous(auto)
    DriverStationSim.setEnabled(on)
    DriverStationSim.notifyNewData()


@pytest.fixture(scope="module")
def drivetrain():
    return Drivetrain()


@pytest.fixture
def setup(drivetrain):
    commands2.CommandScheduler.resetInstance()
    controller = commands2.button.CommandXboxController(0)
    pad = XboxControllerSim(0)
    for axis in (pad.setLeftY, pad.setRightY):
        axis(0)
    pad.setRightBumperButton(False)
    pad.setBButton(False)
    pad.notifyNewData()
    drivetrain.stop()
    enable()
    pauseTiming()
    yield drivetrain, controller, pad
    resumeTiming()
    drivetrain.stop()
    enable(False)
    commands2.CommandScheduler.resetInstance()


def step(drivetrain, seconds):
    """Run the robot loop for a while, 20 ms at a time."""
    scheduler = commands2.CommandScheduler.getInstance()
    for _ in range(max(1, round(seconds / 0.02))):
        stepTiming(0.02)
        scheduler.run()


def output(drivetrain):
    """What each side was last told, -1 to 1."""
    return drivetrain.output


def stopped(drivetrain):
    left, right = output(drivetrain)
    return abs(left) < 0.02 and abs(right) < 0.02


def sticks(pad, left, right):
    """Push the sticks forward by `left` and `right` (forward reads negative)."""
    pad.setLeftY(-left)
    pad.setRightY(-right)
    pad.notifyNewData()


def test_tank_drive_command_follows_the_sticks(setup):
    drivetrain, _, _ = setup
    values = {"left": 0.6, "right": -0.3}
    command = drivetrain.tank_drive_command(lambda: values["left"], lambda: values["right"])
    assert command is not None, "tank_drive_command() should return a command (C.1)"
    assert drivetrain in command.getRequirements(), "the command should require the drivetrain (C.1)"
    command.schedule()
    step(drivetrain, 0.2)
    assert output(drivetrain) == pytest.approx((0.6, -0.3), abs=0.01), "drive at the suppliers' values (C.1)"
    values["left"] = -0.2
    step(drivetrain, 0.2)
    assert output(drivetrain)[0] == pytest.approx(-0.2, abs=0.01), \
        "the command used the stick's first value - call the supplier every loop (C.1)"


def test_default_command_drives_with_deadband(setup):
    drivetrain, controller, pad = setup
    if drivetrain.tank_drive_command(lambda: 0, lambda: 0) is None:
        pytest.fail("write tank_drive_command() first (C.1)")
    robot.configure_bindings(drivetrain, controller)
    assert drivetrain.getDefaultCommand() is not None, "set a default command (C.2)"
    sticks(pad, 0.8, 0.5)
    step(drivetrain, 0.2)
    left, right = output(drivetrain)
    assert left > 0.5 and right > 0.3, "sticks forward should drive both sides forward (C.2)"
    sticks(pad, 0.05, -0.05)
    step(drivetrain, 0.2)
    assert stopped(drivetrain), "a stick that's nearly centred should count as zero (C.2)"


def test_slow_mode_while_bumper_held(setup):
    drivetrain, controller, pad = setup
    robot.configure_bindings(drivetrain, controller)
    sticks(pad, 1.0, 1.0)
    step(drivetrain, 0.2)
    full = output(drivetrain)[0]
    assert full > 0.5, "the sticks should drive the robot first - see C.2"
    pad.setRightBumperButton(True)
    pad.notifyNewData()
    step(drivetrain, 0.2)
    assert output(drivetrain)[0] == pytest.approx(full * 0.5, abs=0.05), "the right bumper should halve the speed (C.3)"
    pad.setRightBumperButton(False)
    pad.notifyNewData()
    step(drivetrain, 0.2)
    assert output(drivetrain)[0] == pytest.approx(full, abs=0.05), "letting go of the bumper should go back to full speed (C.3)"


def test_drive_for_then_stop(setup):
    drivetrain, _, _ = setup
    command = drivetrain.drive_for_command(0.5, 0.6)
    assert command is not None, "drive_for_command() should return a command (C.4)"
    command.schedule()
    step(drivetrain, 0.3)
    assert output(drivetrain) == pytest.approx((0.5, 0.5), abs=0.01), "drive both sides at the speed (C.4)"
    step(drivetrain, 0.6)
    assert not command.isScheduled(), "the command should end after its time (C.4)"
    assert stopped(drivetrain), "the motors should stop when the time's up (C.4)"


def test_turn_for(setup):
    drivetrain, _, _ = setup
    command = drivetrain.turn_for_command(0.4, 0.5)
    assert command is not None, "turn_for_command() should return a command (C.5)"
    command.schedule()
    step(drivetrain, 0.25)
    assert output(drivetrain) == pytest.approx((0.4, -0.4), abs=0.01), "positive turns right: left forward, right back (C.5)"
    step(drivetrain, 0.5)
    assert not command.isScheduled() and stopped(drivetrain), "stop after the time (C.5)"


def test_autos_on_the_chooser(setup):
    drivetrain, _, _ = setup
    chooser = robot.make_auto_chooser(drivetrain)
    assert chooser is not None, "make_auto_chooser() should return a SendableChooser (C.6)"
    assert chooser.getSelected() is not None, "give the chooser a default auto (C.6)"
    square = robot.square_auto(drivetrain)
    wait = robot.wait_then_drive_auto(drivetrain)
    assert square is not None and wait is not None, "write both autos (C.6)"
    assert drivetrain in square.getRequirements(), "the square auto should require the drivetrain (C.6)"

    enable(auto=True)
    wait.schedule()
    step(drivetrain, 1.0)
    assert stopped(drivetrain), "wait then drive should sit still for 2 seconds first (C.6)"
    step(drivetrain, 1.5)
    left, right = output(drivetrain)
    assert left > 0.2 and right > 0.2, "then drive forward (C.6)"
    step(drivetrain, 1.5)
    assert not wait.isScheduled() and stopped(drivetrain), "and stop at the end (C.6)"


def test_b_interrupts_and_stops(setup):
    drivetrain, controller, pad = setup
    robot.configure_bindings(drivetrain, controller)
    command = drivetrain.drive_for_command(0.5, 5)
    assert command is not None, "write drive_for_command() first (C.4)"
    command.schedule()
    step(drivetrain, 0.2)
    assert command.isScheduled()
    pad.setBButton(True)
    pad.notifyNewData()
    step(drivetrain, 0.1)
    pad.setBButton(False)
    pad.notifyNewData()
    step(drivetrain, 0.1)
    assert not command.isScheduled(), "B should interrupt the command that's driving (C.7)"
    assert stopped(drivetrain), "and the robot should stop, with the sticks centred (C.7)"


def test_followers(setup):
    drivetrain, _, _ = setup
    for motor in (drivetrain.left_follower, drivetrain.right_follower):
        assert motor.get_control_mode().refresh().value == signals.ControlModeValue.FOLLOWER

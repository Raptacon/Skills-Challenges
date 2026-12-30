"""
Checks for the controls practical. Two simulated Xbox controllers (driver on
port 0, operator on port 1) move sticks, pull triggers and press buttons. The
robot's clock is paused and stepped 20 ms at a time. The checks read what the
drivetrain was last told to do (`drivetrain.output`).
"""
import commands2
import commands2.button
import pytest
from wpilib.simulation import DriverStationSim, XboxControllerSim, pauseTiming, resumeTiming, stepTiming

import constants
import robot
from subsystems.drivetrain import Drivetrain


@pytest.fixture(scope="module")
def drivetrain():
    return Drivetrain()


def reset(pad):
    for set_axis in (pad.setLeftX, pad.setLeftY, pad.setRightX, pad.setRightY,
                     pad.setLeftTriggerAxis, pad.setRightTriggerAxis):
        set_axis(0)
    pad.setYButton(False)
    pad.setPOV(-1)
    pad.notifyNewData()


@pytest.fixture
def setup(drivetrain):
    commands2.CommandScheduler.resetInstance()
    driver_pad, operator_pad = XboxControllerSim(constants.DRIVER_PORT), XboxControllerSim(constants.OPERATOR_PORT)
    reset(driver_pad)
    reset(operator_pad)
    drivetrain.stop()
    DriverStationSim.setDsAttached(True)
    DriverStationSim.setEnabled(True)
    DriverStationSim.notifyNewData()
    pauseTiming()
    yield drivetrain, driver_pad, operator_pad
    resumeTiming()
    drivetrain.stop()
    DriverStationSim.setEnabled(False)
    DriverStationSim.notifyNewData()
    commands2.CommandScheduler.resetInstance()


@pytest.fixture
def bound(setup):
    drivetrain, driver_pad, operator_pad = setup
    if drivetrain.arcade_drive_command(lambda: 0, lambda: 0) is None:
        pytest.fail("write arcade_drive_command() first (K.1)")
    robot.configure_bindings(drivetrain,
                             commands2.button.CommandXboxController(constants.DRIVER_PORT),
                             commands2.button.CommandXboxController(constants.OPERATOR_PORT))
    step(drivetrain, 0.04)
    return setup


def step(drivetrain, seconds):
    scheduler = commands2.CommandScheduler.getInstance()
    for _ in range(max(1, round(seconds / 0.02))):
        stepTiming(0.02)
        scheduler.run()


def push(pad, left_y=None, right_x=None, right_y=None, right_trigger=None):
    """Move the controls. Sticks: forward and right are positive here (the controller reads forward as negative)."""
    if left_y is not None:
        pad.setLeftY(-left_y)
    if right_x is not None:
        pad.setRightX(right_x)
    if right_y is not None:
        pad.setRightY(-right_y)
    if right_trigger is not None:
        pad.setRightTriggerAxis(right_trigger)
    pad.notifyNewData()


def tap(drivetrain, pad, press, release):
    press()
    pad.notifyNewData()
    step(drivetrain, 0.06)
    release()
    pad.notifyNewData()
    step(drivetrain, 0.06)


def test_arcade_drive_command(setup):
    drivetrain, _, _ = setup
    values = {"forward": 1.0, "turn": 0.0}
    command = drivetrain.arcade_drive_command(lambda: values["forward"], lambda: values["turn"])
    assert command is not None, "arcade_drive_command() should return a command (K.1)"
    command.schedule()
    step(drivetrain, 0.04)
    assert drivetrain.output == pytest.approx((1.0, 1.0), abs=0.01), "full forward drives both sides forward (K.1)"
    values.update(forward=0.0, turn=1.0)
    step(drivetrain, 0.04)
    left, right = drivetrain.output
    assert left > 0.5 and right < -0.5, "a positive turn should turn right: left side forward, right side back (K.1)"
    values.update(forward=0.5, turn=0.0)
    step(drivetrain, 0.04)
    assert drivetrain.output == pytest.approx((0.25, 0.25), abs=0.01), \
        "square the inputs: half stick should give a quarter speed, for finer control (K.1)"


def test_default_is_arcade_on_the_driver_sticks(bound):
    drivetrain, driver, _ = bound
    assert drivetrain.getDefaultCommand() is not None, "set a default command (K.2)"
    push(driver, left_y=1.0)
    step(drivetrain, 0.04)
    assert drivetrain.output == pytest.approx((1.0, 1.0), abs=0.01), "left stick forward drives forward (K.2)"
    push(driver, left_y=0.0, right_x=1.0)
    step(drivetrain, 0.04)
    left, right = drivetrain.output
    assert left > 0.5 and right < -0.5, "right stick to the right turns right (K.2)"
    push(driver, left_y=0.05, right_x=-0.05)
    step(drivetrain, 0.04)
    assert drivetrain.output == pytest.approx((0, 0), abs=0.01), "a nearly centred stick counts as zero (K.2)"


def test_y_toggles_tank(bound):
    drivetrain, driver, _ = bound
    tap(drivetrain, driver, lambda: driver.setYButton(True), lambda: driver.setYButton(False))
    push(driver, left_y=1.0, right_y=-1.0)
    step(drivetrain, 0.04)
    assert drivetrain.output == pytest.approx((1.0, -1.0), abs=0.01), \
        "after Y, each stick drives its own side (tank) (K.3)"
    tap(drivetrain, driver, lambda: driver.setYButton(True), lambda: driver.setYButton(False))
    push(driver, left_y=1.0, right_y=0.0)
    step(drivetrain, 0.04)
    assert drivetrain.output == pytest.approx((1.0, 1.0), abs=0.01), "Y again goes back to arcade (K.3)"


def test_precision_on_the_right_trigger(bound):
    drivetrain, driver, _ = bound
    push(driver, left_y=1.0, right_trigger=0.3)
    step(drivetrain, 0.04)
    assert drivetrain.output[0] == pytest.approx(1.0, abs=0.01), \
        "a trigger pulled less than TRIGGER_THRESHOLD doesn't count (K.4)"
    push(driver, right_trigger=0.8)
    step(drivetrain, 0.04)
    expected = constants.PRECISION_SCALE ** 2  # scaled, then squared by arcade drive
    assert drivetrain.output[0] == pytest.approx(expected, abs=0.01), \
        f"precision mode should scale the sticks by PRECISION_SCALE ({expected:.2f} at full stick) (K.4)"
    push(driver, right_trigger=0.0)
    step(drivetrain, 0.04)
    assert drivetrain.output[0] == pytest.approx(1.0, abs=0.01), "letting go goes back to full speed (K.4)"


def test_operator_nudges(bound):
    drivetrain, driver, operator = bound
    operator.setPOV(0)
    operator.notifyNewData()
    step(drivetrain, 0.1)
    assert drivetrain.output == pytest.approx((constants.NUDGE_SPEED,) * 2, abs=0.01), \
        "the operator's D-pad up nudges forward (K.5)"
    operator.setPOV(-1)
    operator.notifyNewData()
    step(drivetrain, 0.4)
    assert drivetrain.output == pytest.approx((0, 0), abs=0.01), "the nudge stops by itself (K.5)"
    operator.setPOV(180)
    operator.notifyNewData()
    step(drivetrain, 0.1)
    assert drivetrain.output == pytest.approx((-constants.NUDGE_SPEED,) * 2, abs=0.01), \
        "the operator's D-pad down nudges back (K.5)"
    operator.setPOV(-1)
    operator.notifyNewData()
    step(drivetrain, 0.4)
    driver.setPOV(0)
    driver.notifyNewData()
    step(drivetrain, 0.1)
    assert drivetrain.output == pytest.approx((0, 0), abs=0.01), \
        "the nudge belongs to the operator's controller, not the driver's (K.5)"

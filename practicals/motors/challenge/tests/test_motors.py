"""
Checks for the motors practical. Phoenix 6 simulates the TalonFX: the checks
read its configuration back, and drive it with the simulated Driver Station
enabled. The simulator runs in real time, so a few of these take a second or two.
"""
import time

import commands2
import pytest
import wpilib
from phoenix6 import configs, signals
from wpilib.simulation import DriverStationSim

import constants
from subsystems.motors import Motors


def enable(on=True):
    DriverStationSim.setDsAttached(True)
    DriverStationSim.setEnabled(on)
    DriverStationSim.notifyNewData()


def step(motors, seconds):
    """Run the robot loop (scheduler and motor physics) for a while."""
    scheduler = commands2.CommandScheduler.getInstance()
    for _ in range(int(seconds / 0.02)):
        scheduler.run()
        motors.simulationPeriodic()
        time.sleep(0.02)


@pytest.fixture(scope="module")
def made():
    return Motors()


@pytest.fixture
def motors(made):
    if made.leader is None or made.follower is None:
        pytest.fail("create both motors first (M.1)")
    commands2.CommandScheduler.resetInstance()
    yield made
    made.stop()
    enable(False)
    commands2.CommandScheduler.resetInstance()


def leader_config(motors):
    config = configs.TalonFXConfiguration()
    motors.leader.configurator.refresh(config)
    return config


def test_configuration(motors):
    config = leader_config(motors)
    assert config.motor_output.inverted == signals.InvertedValue.CLOCKWISE_POSITIVE, \
        "the leader should count clockwise as positive (M.2)"
    assert config.motor_output.neutral_mode == signals.NeutralModeValue.BRAKE, "brake mode on (M.2)"
    assert config.current_limits.stator_current_limit_enable, "turn the stator current limit on (M.2)"
    assert config.current_limits.stator_current_limit == pytest.approx(constants.CURRENT_LIMIT_A), \
        "use constants.CURRENT_LIMIT_A for the current limit (M.2)"
    assert config.slot0.k_p == pytest.approx(constants.POSITION_KP), "slot 0's kP comes from constants (M.2)"
    assert config.slot0.k_d == pytest.approx(constants.POSITION_KD), "slot 0's kD comes from constants (M.2)"


def test_follower(motors):
    mode = motors.follower.get_control_mode().refresh().value
    assert mode == signals.ControlModeValue.FOLLOWER, f"the follower is in {mode}, not following (M.3)"


def test_spin(motors):
    enable()
    motors.spin(0.5)
    step(motors, 0.5)  # let it spin up: a stalled motor hits the current limit
    mode = motors.leader.get_control_mode().refresh().value
    assert mode in (signals.ControlModeValue.DUTY_CYCLE_OUT, signals.ControlModeValue.DUTY_CYCLE_FOC), \
        f"spin() should use a DutyCycleOut request, not {mode} (M.4)"
    assert motors.leader.get_duty_cycle().refresh().value == pytest.approx(0.5, abs=0.05), \
        "spin(0.5) should run the leader at half output (M.4)"
    assert motors.get_velocity() > 0, "spin(0.5) should turn the motor forward (M.4)"


def test_move_to_position(motors):
    enable()
    motors.stop()
    step(motors, 1)  # spin() left it turning
    target = motors.get_position() + 3
    motors.move_to(target)
    step(motors, 1.5)
    assert motors.at_position(target), \
        f"asked for {target:.2f} rotations, got {motors.get_position():.2f} (M.5)"


def test_coast_keeps_the_rest(motors):
    motors.set_brake(False)
    config = leader_config(motors)
    assert config.motor_output.neutral_mode == signals.NeutralModeValue.COAST, "set_brake(False) should coast (M.6)"
    assert config.motor_output.inverted == signals.InvertedValue.CLOCKWISE_POSITIVE, \
        "switching to coast undid the inversion - change only the neutral mode (M.6)"
    assert config.current_limits.stator_current_limit_enable, \
        "switching to coast undid the current limit - change only the neutral mode (M.6)"
    motors.set_brake(True)
    assert leader_config(motors).motor_output.neutral_mode == signals.NeutralModeValue.BRAKE, \
        "set_brake(True) should brake (M.6)"


def test_move_to_command_finishes_there(motors):
    enable()
    target = motors.get_position() - 2
    command = motors.move_to_command(target)
    assert command is not None, "move_to_command() should return a command (M.7)"
    command.schedule()
    step(motors, 0.1)
    assert command.isScheduled(), "the command shouldn't finish before the motor gets there (M.7)"
    for _ in range(10):
        step(motors, 0.25)
        if not command.isScheduled():
            break
    assert not command.isScheduled(), "the command should end once the motor is there (M.7)"
    assert motors.at_position(target), f"the command ended at {motors.get_position():.2f}, not {target:.2f} (M.7)"

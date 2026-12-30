"""
Checks for the distance and angle practical. The drivetrain's simulator stands in
for greenbot: the robot's clock is paused and stepped 20 ms at a time, and each
step runs the commands and then the physics. The checks run some routines on a
full battery and a tired one, and with one side weaker, and look at where the
robot ends up.
"""
import math

import commands2
import pytest
from wpilib.simulation import DriverStationSim, pauseTiming, resumeTiming, stepTiming

import commands
import constants
from subsystems.drivetrain import Drivetrain


@pytest.fixture(scope="module")
def made():
    return Drivetrain()


@pytest.fixture
def drivetrain(made):
    commands2.CommandScheduler.resetInstance()
    made.stop()
    made.battery, made.left_scale = 12.0, 1.0
    made.sim_reset()  # back to the origin, stopped, with both encoders at zero
    DriverStationSim.setDsAttached(True)
    DriverStationSim.setAutonomous(True)
    DriverStationSim.setEnabled(True)
    DriverStationSim.notifyNewData()
    pauseTiming()
    yield made
    resumeTiming()
    DriverStationSim.setEnabled(False)
    DriverStationSim.notifyNewData()
    commands2.CommandScheduler.resetInstance()


def run(drivetrain, command, step, limit=10.0):
    """Run a command until it ends (or `limit` seconds), then let the robot settle. Returns the time taken."""
    assert command is not None, f"write {step} first - it returned None"
    scheduler = commands2.CommandScheduler.getInstance()
    command.schedule()
    t = 0.0
    while command.isScheduled() and t < limit:
        stepTiming(0.02)
        scheduler.run()
        drivetrain.simulationPeriodic()
        t += 0.02
    assert not command.isScheduled(), f"the command was still running after {limit} s - does it end? ({step})"
    for _ in range(25):  # half a second for the robot to stop rolling
        drivetrain.simulationPeriodic()
    return t


@pytest.mark.parametrize("battery", [12.0, 9.5])
def test_drive_distance(drivetrain, battery):
    drivetrain.battery = battery
    run(drivetrain, commands.drive_distance(drivetrain, 1.5), "D.1")
    assert drivetrain.get_distance() == pytest.approx(1.5, abs=0.06), \
        f"asked for 1.5 m on a {battery} V battery, drove {drivetrain.get_distance():.2f} m (D.1)"


def test_drive_back_from_where_it_is(drivetrain):
    run(drivetrain, commands.drive_distance(drivetrain, 1.0), "D.1")
    run(drivetrain, commands.drive_distance(drivetrain, -0.5), "D.1")
    assert drivetrain.get_distance() == pytest.approx(0.5, abs=0.06), \
        "a second drive should measure from where the robot is, not from the start (D.1)"


def test_drive_stops_moving(drivetrain):
    run(drivetrain, commands.drive_distance(drivetrain, 1.0), "D.1")
    assert drivetrain.output == (0, 0), "stop the motors when the drive ends (D.1)"


@pytest.mark.parametrize("battery", [12.0, 9.5])
def test_turn_by(drivetrain, battery):
    drivetrain.battery = battery
    run(drivetrain, commands.turn_by(drivetrain, 90), "D.2")
    assert drivetrain.get_heading() == pytest.approx(90, abs=3), \
        f"asked to turn 90 degrees left on a {battery} V battery, faced {drivetrain.get_heading():.1f} (D.2)"
    run(drivetrain, commands.turn_by(drivetrain, -45), "D.2")
    assert drivetrain.get_heading() == pytest.approx(45, abs=3), "negative turns right, from where it's facing (D.2)"


def test_turn_takes_the_short_way(drivetrain):
    drivetrain.sim_reset(heading=170)
    took = run(drivetrain, commands.turn_by(drivetrain, 20), "D.2")
    assert abs(drivetrain.get_heading() - (-170)) < 3, \
        f"170 + 20 is -170: it should end facing -170, not {drivetrain.get_heading():.1f} (D.2)"
    assert took < 2.5, "a 20 degree turn across 180 should be quick - is the input continuous? (D.2)"


def test_drive_holds_its_heading(drivetrain):
    drivetrain.left_scale = 0.85  # the left side is weaker, so the robot pulls left
    run(drivetrain, commands.drive_distance(drivetrain, 2.0), "D.3")
    assert abs(drivetrain.get_heading()) < 3, \
        f"with one side weaker it drifted to {drivetrain.get_heading():.1f} degrees - hold the heading (D.3)"


def test_square_ends_where_it_started(drivetrain):
    drivetrain.battery = 10.5
    run(drivetrain, commands.square(drivetrain, 1.0), "D.4", limit=30)
    pose = drivetrain.get_pose()
    assert math.hypot(pose.X(), pose.Y()) < 0.15, \
        f"after the square the robot is {math.hypot(pose.X(), pose.Y()):.2f} m from where it started (D.4)"
    assert abs(drivetrain.get_heading()) < 5, "and facing the same way (D.4)"

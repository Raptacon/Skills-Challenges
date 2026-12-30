"""
Checks for the path following practical. The drivetrain's simulator stands in
for greenbot and knows where the robot really is. The robot's clock is paused
and stepped 20 ms at a time; each step runs the scheduler (commands, and the
drivetrain's periodic for odometry) and then the physics.
"""
import json
import os

import commands2
import hal
import pytest
from pathplannerlib.auto import AutoBuilder
from pathplannerlib.path import PathPlannerPath
from wpilib.simulation import DriverStationSim, pauseTiming, resumeTiming, stepTiming
from wpimath.geometry import Transform2d
from wpimath.kinematics import ChassisSpeeds

import constants
import paths
from subsystems.drivetrain import Drivetrain

PATHS = os.path.join(os.path.dirname(__file__), "..", "deploy", "pathplanner", "paths")


@pytest.fixture(scope="module")
def made():
    drivetrain = Drivetrain()
    paths.configure(drivetrain)
    return drivetrain


@pytest.fixture
def drivetrain(made):
    commands2.CommandScheduler.resetInstance()
    commands2.CommandScheduler.getInstance().registerSubsystem(made)
    made.stop()
    made.battery, made.left_scale = 12.0, 1.0
    made.sim_reset()
    DriverStationSim.setAllianceStationId(hal.AllianceStationID.kBlue1)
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


def tick(drivetrain, n=1):
    scheduler = commands2.CommandScheduler.getInstance()
    for _ in range(n):
        stepTiming(0.02)
        scheduler.run()
        drivetrain.simulationPeriodic()


def follow(drivetrain, name, step):
    """Follow a path; return where the robot really ended and where the path ends, and
    where odometry started and where the path starts."""
    command = paths.follow(drivetrain, name)
    assert command is not None, f"follow() should return a command ({step})"
    command.schedule()
    tick(drivetrain, 2)  # the reset runs first
    start = drivetrain.get_pose()
    moved_at_start = drivetrain.sim.getPose()
    t = 0.0
    while command.isScheduled() and t < 20:
        tick(drivetrain)
        t += 0.02
    assert not command.isScheduled(), f"following {name} was still running after 20 s ({step})"
    tick(drivetrain, 25)
    # where the robot really is: the start, moved by what the simulator says it really did since then
    moved = drivetrain.sim.getPose().relativeTo(moved_at_start)
    real = start.transformBy(Transform2d(moved.translation(), moved.rotation()))
    path = PathPlannerPath.fromPathFile(name)
    if paths.on_red_alliance():
        path = path.flipPath()
    return real, path.getPathPoses()[-1], start, path.getStartingDifferentialPose()


def test_speeds_from_the_wheels(drivetrain):
    drivetrain.drive(0.4, 0.4)
    tick(drivetrain, 50)
    speeds = drivetrain.get_speeds()
    assert speeds is not None, "get_speeds() should return ChassisSpeeds (P.1)"
    both = (drivetrain.get_left_speed() + drivetrain.get_right_speed()) / 2
    assert speeds.vx == pytest.approx(both, abs=0.02), "driving straight, vx is the wheels' speed (P.1)"
    assert abs(speeds.omega) < 0.05, "and it isn't turning (P.1)"
    drivetrain.drive(-0.3, 0.3)
    tick(drivetrain, 50)
    assert drivetrain.get_speeds().omega > 0.5, "right side forward turns left: omega is positive (P.1)"


def test_drive_by_speed(drivetrain):
    drivetrain.drive_speeds(ChassisSpeeds(1.0, 0, 0))
    left, right = drivetrain.output
    expected = constants.DRIVE_KV / 12
    assert (left, right) == pytest.approx((expected, expected), abs=0.01), \
        f"1 m/s forward needs DRIVE_KV volts, {expected:.3f} of full output, on both sides (P.2)"
    drivetrain.drive_speeds(ChassisSpeeds(0, 0, 2.0))
    left, right = drivetrain.output
    side = 2.0 * constants.TRACK_WIDTH_M / 2 * constants.DRIVE_KV / 12
    assert (left, right) == pytest.approx((-side, side), abs=0.01), \
        "turning left at 2 rad/s: the left side goes back and the right forward, each at omega x half the track width (P.2)"


def test_path_planner_is_configured(drivetrain):
    assert AutoBuilder.isConfigured(), "configure AutoBuilder in paths.configure() (P.3)"


@pytest.mark.parametrize("battery", [12.0, 10.5])
def test_follows_the_example(drivetrain, battery):
    drivetrain.battery = battery
    real, end, _, _ = follow(drivetrain, "Example S curve", "P.5")
    gap = real.translation().distance(end.translation())
    assert gap < 0.1, f"on a {battery} V battery the robot ended {gap:.2f} m from the end of the path (P.5)"


def test_mirrored_on_red(drivetrain):
    DriverStationSim.setAllianceStationId(hal.AllianceStationID.kRed1)
    DriverStationSim.notifyNewData()
    assert paths.on_red_alliance(), "on_red_alliance() should be True on the red alliance (P.4)"
    real, end, start, path_start = follow(drivetrain, "Example S curve", "P.4")
    assert start.translation().distance(path_start.translation()) < 0.05, \
        "on red, odometry should start at the mirrored path's start - flip the path before resetting (P.5)"
    gap = real.translation().distance(end.translation())
    assert gap < 0.1, f"on red, the robot ended {gap:.2f} m from the mirrored path's end (P.4)"
    assert real.X() > 8, "on red, the path should be on the red half of the field (P.4)"


def test_your_own_path(drivetrain):
    file = os.path.join(PATHS, "Practical.path")
    assert os.path.exists(file), "draw a path called Practical in PathPlanner (P.6)"
    with open(file) as f:
        drawn = json.load(f)
    assert len(drawn["waypoints"]) >= 3, "the Practical path needs at least three waypoints (P.6)"
    assert abs(abs(drawn["goalEndState"]["rotation"]) - 180) < 10, \
        "the Practical path should end facing back the way it started (P.6)"
    real, end, _, _ = follow(drivetrain, "Practical", "P.6")
    gap = real.translation().distance(end.translation())
    assert gap < 0.15, f"the robot ended {gap:.2f} m from the end of your path (P.6)"

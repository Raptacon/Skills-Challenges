"""
Checks for the odometry practical. The drivetrain's simulator stands in for
greenbot and knows where the robot really is; the checks compare that with
where odometry thinks it is. The robot's clock is paused and stepped 20 ms at a
time, and each step runs the scheduler (commands and the drivetrain's periodic)
and then the physics.
"""
import math

import commands2
import pytest
import wpilib
from wpilib.simulation import DriverStationSim, pauseTiming, resumeTiming, stepTiming
from wpimath.geometry import Pose2d, Rotation2d, Transform2d, Translation2d

import commands
from subsystems.drivetrain import Drivetrain

START = Pose2d(2.0, 4.0, Rotation2d.fromDegrees(0))


@pytest.fixture(scope="module")
def made():
    return Drivetrain()


@pytest.fixture
def drivetrain(made):
    if made.odometry is None:
        pytest.fail("create the odometry first (O.1)")
    commands2.CommandScheduler.resetInstance()
    commands2.CommandScheduler.getInstance().registerSubsystem(made)
    made.stop()
    made.battery, made.left_scale = 12.0, 1.0
    made.sim_reset()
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


def run(drivetrain, command, limit=30.0):
    command.schedule()
    t = 0.0
    while command.isScheduled() and t < limit:
        tick(drivetrain)
        t += 0.02
    assert not command.isScheduled(), f"the command was still running after {limit} s"
    tick(drivetrain, 25)


def true_pose(start):
    """Where the robot really is: `start`, moved by what the simulator says it really did."""
    moved = drivetrain_sim_pose[0]()
    return start.transformBy(Transform2d(moved.translation(), moved.rotation()))


drivetrain_sim_pose = [None]


def check_pose(drivetrain, start, step, tolerance=0.05):
    drivetrain_sim_pose[0] = drivetrain.sim_true_offset
    pose, real = drivetrain.get_pose(), true_pose(start)
    assert pose is not None, f"get_pose() should return a Pose2d ({step})"
    gap = pose.translation().distance(real.translation())
    assert gap < tolerance, \
        f"odometry says ({pose.X():.2f}, {pose.Y():.2f}), the robot is really at ({real.X():.2f}, {real.Y():.2f}) ({step})"
    angle = abs((pose.rotation() - real.rotation()).degrees())
    assert angle < 2, f"odometry faces {pose.rotation().degrees():.1f}, the robot {real.rotation().degrees():.1f} ({step})"


def test_odometry_follows_a_straight_drive(drivetrain):
    drivetrain.reset_pose(Pose2d())
    run(drivetrain, commands.drive_distance(drivetrain, 1.5))
    assert drivetrain.get_pose().X() == pytest.approx(1.5, abs=0.06), \
        "after driving 1.5 m forward from (0, 0), odometry should say x is about 1.5 - update it every loop (O.2)"
    check_pose(drivetrain, Pose2d(), "O.2")


def test_reset_pose_puts_the_robot_on_the_field(drivetrain):
    drivetrain.reset_pose(START)
    tick(drivetrain, 2)
    pose = drivetrain.get_pose()
    assert (pose.X(), pose.Y()) == pytest.approx((START.X(), START.Y()), abs=0.01), \
        f"after reset_pose to (2, 4), odometry says ({pose.X():.2f}, {pose.Y():.2f}) (O.3)"


def test_reset_pose_keeps_counting_from_there(drivetrain):
    run(drivetrain, commands.drive_distance(drivetrain, 1.0))  # the encoders aren't at zero any more
    facing_left = Pose2d(5.0, 2.0, Rotation2d.fromDegrees(90))
    drivetrain.reset_pose(facing_left)  # odometry now faces 90, though the gyro reads about 0
    run(drivetrain, commands.drive_distance(drivetrain, 1.0))
    pose = drivetrain.get_pose()
    assert (pose.X(), pose.Y()) == pytest.approx((5.0, 3.0), abs=0.06), \
        f"facing 90 degrees from (5, 2), 1 m forward is (5, 3) - odometry says ({pose.X():.2f}, {pose.Y():.2f}) (O.3)"


def test_square_tracks_the_whole_way(drivetrain):
    drivetrain.reset_pose(START)
    drivetrain_sim_pose[0] = drivetrain.sim_true_offset
    command = commands.square(drivetrain, 1.0)
    command.schedule()
    worst = 0.0
    for _ in range(int(30 / 0.02)):
        if not command.isScheduled():
            break
        tick(drivetrain)
        drivetrain.periodic()  # odometry runs before the physics each loop, so catch it up first
        worst = max(worst, drivetrain.get_pose().translation().distance(true_pose(START).translation()))
    assert worst < 0.05, f"odometry was {worst:.2f} m from the real robot partway round the square (O.2)"
    check_pose(drivetrain, START, "O.2")


def test_field_on_the_dashboard(drivetrain):
    drivetrain.reset_pose(START)
    run(drivetrain, commands.drive_distance(drivetrain, 0.5))
    field = getattr(drivetrain, "field", None)
    assert isinstance(field, wpilib.Field2d), "make a wpilib.Field2d and put it on the dashboard as Field (O.4)"
    shown = field.getRobotPose()
    assert shown.translation().distance(drivetrain.get_pose().translation()) < 0.01, \
        "the dashboard's field should show odometry's pose every loop (O.4)"


def test_go_to_a_point(drivetrain):
    drivetrain.reset_pose(START)
    run(drivetrain, commands.drive_distance(drivetrain, 1.5))
    run(drivetrain, commands.turn_by(drivetrain, 70))
    run(drivetrain, commands.drive_distance(drivetrain, 1.0))
    command = commands.go_to(drivetrain, START.translation())
    assert command is not None, "go_to() should return a command (O.5)"
    run(drivetrain, command)
    real = true_pose(START)
    gap = real.translation().distance(START.translation())
    assert gap < 0.15, f"go_to the start ended {gap:.2f} m from it (O.5)"


def test_go_to_works_twice(drivetrain):
    drivetrain.reset_pose(START)
    there = Translation2d(3.0, 5.0)
    back = Translation2d(2.0, 4.0)
    to_there = commands.go_to(drivetrain, there)
    assert to_there is not None, "go_to() should return a command (O.5)"
    run(drivetrain, to_there)
    run(drivetrain, commands.go_to(drivetrain, back))
    run(drivetrain, to_there)  # the same command again, from somewhere else
    gap = true_pose(START).translation().distance(there)
    assert gap < 0.15, \
        f"running the same go_to again ended {gap:.2f} m away - work out the turn when it starts (O.5)"

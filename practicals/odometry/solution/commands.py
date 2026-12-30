"""
Driving by measurement: a distance with the encoders, an angle with the gyro -
from the Distance and angle practical, done for you. go_to() at the bottom is
yours.
"""
import commands2
from wpimath.controller import PIDController
from wpimath.geometry import Rotation2d, Translation2d

import constants
from subsystems.drivetrain import Drivetrain


def clamp(value: float) -> float:
    return max(-constants.MAX_OUTPUT, min(constants.MAX_OUTPUT, value))


def drive_distance(drivetrain: Drivetrain, meters: float) -> commands2.Command:
    """Drive straight `meters` forward (negative is back), and end there."""
    distance = PIDController(constants.DISTANCE_KP, 0, 0)
    distance.setTolerance(constants.DISTANCE_TOLERANCE_M, constants.DISTANCE_SPEED_TOLERANCE_MPS)
    heading = PIDController(constants.HEADING_KP, 0, 0)
    heading.enableContinuousInput(-180, 180)
    start = {}

    def begin():
        start["distance"] = drivetrain.get_distance()
        start["heading"] = drivetrain.get_heading()
        distance.reset()
        heading.reset()
        distance.setSetpoint(start["distance"] + meters)
        heading.setSetpoint(start["heading"])

    def run():
        forward = clamp(distance.calculate(drivetrain.get_distance()))
        correction = heading.calculate(drivetrain.get_heading())  # positive turns left
        drivetrain.drive(forward - correction, forward + correction)

    return (drivetrain.runOnce(begin)
            .andThen(drivetrain.run(run).until(distance.atSetpoint))
            .finallyDo(lambda interrupted: drivetrain.stop()))


def turn_by(drivetrain: Drivetrain, degrees: float) -> commands2.Command:
    """Turn in place by `degrees`: positive is counter-clockwise (left)."""
    # the input is continuous: it takes the short way round.
    turn = PIDController(constants.TURN_KP, 0, 0)
    turn.enableContinuousInput(-180, 180)
    turn.setTolerance(constants.TURN_TOLERANCE_DEG, constants.TURN_SPEED_TOLERANCE_DPS)

    def begin():
        turn.reset()
        turn.setSetpoint(drivetrain.get_heading() + degrees)

    def run():
        output = clamp(turn.calculate(drivetrain.get_heading()))
        drivetrain.drive(-output, output)  # positive turns left: right side forward

    return (drivetrain.runOnce(begin)
            .andThen(drivetrain.run(run).until(turn.atSetpoint))
            .finallyDo(lambda interrupted: drivetrain.stop()))


def square(drivetrain: Drivetrain, side_m: float = 1.0) -> commands2.Command:
    return commands2.cmd.sequence(*[
        drive_distance(drivetrain, side_m).andThen(turn_by(drivetrain, 90)) for _ in range(4)])


def go_to(drivetrain: Drivetrain, target: Translation2d) -> commands2.Command:
    """Turn to face `target` (a point on the field), then drive to it."""
    # O.5 - the turn and the distance depend on where the robot is when the command
    # starts, so build the real command then: a DeferredCommand calls the function
    # each time it starts
    def build():
        pose = drivetrain.get_pose()
        offset = target - pose.translation()
        facing = Rotation2d(offset.X(), offset.Y())
        turn = (facing - pose.rotation()).degrees()
        return turn_by(drivetrain, turn).andThen(drive_distance(drivetrain, offset.norm()))

    return commands2.DeferredCommand(build, drivetrain)

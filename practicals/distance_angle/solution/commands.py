"""
Driving by measurement: a distance with the encoders, an angle with the gyro.
"""
import commands2
from wpimath.controller import PIDController

import constants
from subsystems.drivetrain import Drivetrain


def clamp(value: float) -> float:
    return max(-constants.MAX_OUTPUT, min(constants.MAX_OUTPUT, value))


def drive_distance(drivetrain: Drivetrain, meters: float) -> commands2.Command:
    """Drive straight `meters` forward (negative is back), and end there."""
    # D.1 - a PID controller on the distance
    distance = PIDController(constants.DISTANCE_KP, 0, 0)
    distance.setTolerance(constants.DISTANCE_TOLERANCE_M, constants.DISTANCE_SPEED_TOLERANCE_MPS)
    # D.3 - and one on the heading, to keep it straight
    heading = PIDController(constants.HEADING_KP, 0, 0)
    heading.enableContinuousInput(-180, 180)
    start = {}

    def begin():
        # measure from where the robot is now, not from where it started the match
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

    # D.1 - end when it's there and has stopped
    return (drivetrain.runOnce(begin)
            .andThen(drivetrain.run(run).until(distance.atSetpoint))
            .finallyDo(lambda interrupted: drivetrain.stop()))


def turn_by(drivetrain: Drivetrain, degrees: float) -> commands2.Command:
    """Turn in place by `degrees`: positive is counter-clockwise (left)."""
    # D.2 - a PID controller on the heading. -180 and 180 are the same direction, so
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
    # D.4 - four sides: drive the side, then turn left 90 degrees
    return commands2.cmd.sequence(*[
        drive_distance(drivetrain, side_m).andThen(turn_by(drivetrain, 90)) for _ in range(4)])

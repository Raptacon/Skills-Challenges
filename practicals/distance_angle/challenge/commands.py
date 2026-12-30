"""
Driving by measurement: a distance with the encoders, an angle with the gyro.
"""
import commands2
from wpimath.controller import PIDController

import constants
from subsystems.drivetrain import Drivetrain


def clamp(value: float) -> float:
    """Keep an output within MAX_OUTPUT."""
    return max(-constants.MAX_OUTPUT, min(constants.MAX_OUTPUT, value))


def drive_distance(drivetrain: Drivetrain, meters: float) -> commands2.Command:
    """Drive straight `meters` forward (negative is back), and end there."""
    # ***
    # FOR YOU (D.1, then D.3)

    return None

    # ***


def turn_by(drivetrain: Drivetrain, degrees: float) -> commands2.Command:
    """Turn in place by `degrees`: positive is counter-clockwise (left)."""
    # ***
    # FOR YOU (D.2)

    return None

    # ***


def square(drivetrain: Drivetrain, side_m: float = 1.0) -> commands2.Command:
    # ***
    # FOR YOU (D.4)

    return None

    # ***

"""
Greenbot's autonomous routines, built from the drivetrain's and intake's commands.
"""
import commands2
import wpilib

import constants
from subsystems.drivetrain import Drivetrain
from subsystems.intake import Intake


def eject(intake: Intake, seconds: float = 1.0) -> commands2.Command:
    """Push the game piece out for a time. Written for you as an example."""
    return intake.run_command(constants.EJECT_SPEED).withTimeout(seconds)


def score_and_leave(drivetrain: Drivetrain, intake: Intake) -> commands2.Command:
    # ***
    # FOR YOU (A.1)

    return None

    # ***


def drive_and_intake(drivetrain: Drivetrain, intake: Intake, seconds: float) -> commands2.Command:
    # ***
    # FOR YOU (A.2)

    return None

    # ***


def turn_around_and_wait(drivetrain: Drivetrain, seconds: float) -> commands2.Command:
    # ***
    # FOR YOU (A.3)

    return None

    # ***


def two_piece(drivetrain: Drivetrain, intake: Intake) -> commands2.Command:
    # ***
    # FOR YOU (A.4)

    return None

    # ***


def make_auto_chooser(drivetrain: Drivetrain, intake: Intake) -> wpilib.SendableChooser:
    # ***
    # FOR YOU (A.5)

    return wpilib.SendableChooser()

    # ***


def get_autonomous_command(chooser: wpilib.SendableChooser) -> commands2.Command:
    # ***
    # FOR YOU (A.6)

    return chooser.getSelected()

    # ***

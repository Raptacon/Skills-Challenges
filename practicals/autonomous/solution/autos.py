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
    # A.1 - one after the other: score the preloaded piece, then back away 2 s
    return commands2.cmd.sequence(
        eject(intake),
        drivetrain.drive_for_command(-constants.AUTO_SPEED, 2),
    )


def drive_and_intake(drivetrain: Drivetrain, intake: Intake, seconds: float) -> commands2.Command:
    # A.2 - the drive decides when it's over: the intake runs until the drive ends
    return drivetrain.drive_for_command(constants.AUTO_SPEED, seconds).deadlineFor(
        intake.run_command(constants.INTAKE_SPEED))


def turn_around_and_wait(drivetrain: Drivetrain, seconds: float) -> commands2.Command:
    # A.3 - both at once, and done when both are done: turn around while waiting
    # for a partner robot to get clear
    return commands2.cmd.parallel(
        drivetrain.turn_for_command(constants.AUTO_SPEED, constants.TURN_AROUND_SECONDS),
        commands2.cmd.waitSeconds(seconds),
    )


def two_piece(drivetrain: Drivetrain, intake: Intake) -> commands2.Command:
    # A.4 - routines made of routines
    return commands2.cmd.sequence(
        eject(intake),
        turn_around_and_wait(drivetrain, 2),
        drive_and_intake(drivetrain, intake, 2),
        drivetrain.turn_for_command(constants.AUTO_SPEED, constants.TURN_AROUND_SECONDS),
        drivetrain.drive_for_command(constants.AUTO_SPEED, 2),
        eject(intake),
    )


def make_auto_chooser(drivetrain: Drivetrain, intake: Intake) -> wpilib.SendableChooser:
    # A.5 - "Do nothing" is the default, so a forgotten chooser never drives the robot
    chooser = wpilib.SendableChooser()
    chooser.setDefaultOption("Do nothing", commands2.cmd.none())
    chooser.addOption("Score and leave", score_and_leave(drivetrain, intake))
    chooser.addOption("Two piece", two_piece(drivetrain, intake))
    wpilib.SmartDashboard.putData("Auto", chooser)
    return chooser


def get_autonomous_command(chooser: wpilib.SendableChooser) -> commands2.Command:
    # A.6 - whatever is picked, it can't run past the end of the autonomous period
    return chooser.getSelected().withTimeout(constants.AUTO_PERIOD_SECONDS)

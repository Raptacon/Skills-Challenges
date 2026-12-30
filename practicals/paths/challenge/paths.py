"""
Following PathPlanner paths. The paths are in deploy/pathplanner/paths, drawn in
the PathPlanner app.
"""
import commands2
import wpilib
from pathplannerlib.auto import AutoBuilder
from pathplannerlib.config import RobotConfig
from pathplannerlib.controller import PPLTVController
from pathplannerlib.path import PathPlannerPath

from subsystems.drivetrain import Drivetrain


def on_red_alliance() -> bool:
    # ***
    # FOR YOU (P.4)

    return False

    # ***


def configure(drivetrain: Drivetrain) -> None:
    # ***
    # FOR YOU (P.3)

    pass

    # ***


def follow(drivetrain: Drivetrain, name: str) -> commands2.Command:
    # ***
    # FOR YOU (P.5)

    return commands2.cmd.none()

    # ***

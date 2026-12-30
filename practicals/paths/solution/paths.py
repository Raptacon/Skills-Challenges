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
    # P.4 - paths are drawn from the blue side; on red, PathPlanner mirrors them
    return wpilib.DriverStation.getAlliance() == wpilib.DriverStation.Alliance.kRed


def configure(drivetrain: Drivetrain) -> None:
    # P.3 - tell PathPlanner how to read and drive this robot. The LTV controller
    # steers a differential drive back onto the path when it drifts off.
    AutoBuilder.configure(
        drivetrain.get_pose,
        drivetrain.reset_pose,
        drivetrain.get_speeds,
        drivetrain.drive_speeds,
        PPLTVController(0.02),
        RobotConfig.fromGUISettings(),
        on_red_alliance,
        drivetrain,
    )


def follow(drivetrain: Drivetrain, name: str) -> commands2.Command:
    # P.5 - put odometry at the path's start, then follow it. The start comes from
    # the path, mirrored for red, when the command runs.
    path = PathPlannerPath.fromPathFile(name)

    def start():
        p = path.flipPath() if on_red_alliance() else path
        drivetrain.reset_pose(p.getStartingDifferentialPose())

    return drivetrain.runOnce(start).andThen(AutoBuilder.followPath(path))

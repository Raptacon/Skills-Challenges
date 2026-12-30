import commands2
import wpilib
from wpimath.geometry import Pose2d, Rotation2d, Translation2d

import commands
import constants
from subsystems.drivetrain import Drivetrain

START = Pose2d(constants.START_X, constants.START_Y, Rotation2d.fromDegrees(constants.START_HEADING))


class OdometryRobot(commands2.TimedCommandRobot):
    """
    Greenbot knowing where it is. Autonomous starts by telling odometry where the
    robot was placed; the autos are on the dashboard's Auto chooser.
    """

    def robotInit(self):
        self.drivetrain = Drivetrain()
        self.drivetrain.reset_pose(START)
        self.chooser = wpilib.SendableChooser()
        self.chooser.setDefaultOption("Do nothing", commands2.cmd.none())
        self.chooser.addOption("Square", commands.square(self.drivetrain))
        self.chooser.addOption("Wander, then go back to the start", commands2.cmd.sequence(
            commands.drive_distance(self.drivetrain, 1.5),
            commands.turn_by(self.drivetrain, 60),
            commands.drive_distance(self.drivetrain, 1.0),
            commands.go_to(self.drivetrain, START.translation()),
        ))
        wpilib.SmartDashboard.putData("Auto", self.chooser)
        self.auto = None

    def autonomousInit(self):
        self.drivetrain.reset_pose(START)
        self.auto = self.chooser.getSelected()
        if self.auto is not None:
            self.auto.schedule()

    def teleopInit(self):
        if self.auto is not None:
            self.auto.cancel()

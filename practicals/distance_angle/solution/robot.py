import commands2
import wpilib

import commands
from subsystems.drivetrain import Drivetrain


class DistanceAngleRobot(commands2.TimedCommandRobot):
    """
    Greenbot driving by measurement. The autos are on the dashboard's Auto chooser.
    """

    def robotInit(self):
        self.drivetrain = Drivetrain()
        self.chooser = wpilib.SendableChooser()
        self.chooser.setDefaultOption("Do nothing", commands2.cmd.none())
        self.chooser.addOption("Drive 2 m", commands.drive_distance(self.drivetrain, 2))
        self.chooser.addOption("Turn 90", commands.turn_by(self.drivetrain, 90))
        self.chooser.addOption("Square", commands.square(self.drivetrain))
        wpilib.SmartDashboard.putData("Auto", self.chooser)
        self.auto = None

    def autonomousInit(self):
        self.auto = self.chooser.getSelected()
        if self.auto is not None:
            self.auto.schedule()

    def teleopInit(self):
        if self.auto is not None:
            self.auto.cancel()

import commands2
import wpilib

import paths
from subsystems.drivetrain import Drivetrain


class PathsRobot(commands2.TimedCommandRobot):
    """
    Greenbot following PathPlanner paths, picked on the dashboard's Auto chooser.
    """

    def robotInit(self):
        self.drivetrain = Drivetrain()
        paths.configure(self.drivetrain)
        self.chooser = wpilib.SendableChooser()
        self.chooser.setDefaultOption("Do nothing", commands2.cmd.none())
        self.chooser.addOption("Example S curve", paths.follow(self.drivetrain, "Example S curve"))
        self.chooser.addOption("Practical", paths.follow(self.drivetrain, "Practical"))
        wpilib.SmartDashboard.putData("Auto", self.chooser)
        self.auto = None

    def autonomousInit(self):
        self.auto = self.chooser.getSelected()
        if self.auto is not None:
            self.auto.schedule()

    def teleopInit(self):
        if self.auto is not None:
            self.auto.cancel()

import commands2

import autos
from subsystems.drivetrain import Drivetrain
from subsystems.intake import Intake


class AutonomousRobot(commands2.TimedCommandRobot):
    """
    Greenbot with an intake, and a chooser of autonomous routines.
    """

    def robotInit(self):
        self.drivetrain = Drivetrain()
        self.intake = Intake()
        self.auto_chooser = autos.make_auto_chooser(self.drivetrain, self.intake)
        self.auto = None

    def autonomousInit(self):
        self.auto = autos.get_autonomous_command(self.auto_chooser)
        if self.auto is not None:
            self.auto.schedule()

    def teleopInit(self):
        if self.auto is not None:
            self.auto.cancel()

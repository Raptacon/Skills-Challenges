import commands2
import wpilib

from subsystems.health import Health


def start_logging() -> None:
    # FOR YOU (D.5) - record NetworkTables and the Driver Station (enabled, mode, joysticks) to a .wpilog file
    pass


class DiagnosticsRobot(commands2.TimedCommandRobot):
    """
    Labbot's power on the dashboard, with warnings, and a log of every run.
    """

    def robotInit(self):
        self.health = Health()
        if wpilib.RobotBase.isReal():   # the simulator would fill the project folder with logs
            start_logging()

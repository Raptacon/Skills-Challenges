import commands2
import commands2.button

from subsystems.sensors import Sensors


def configure_bindings(sensors: Sensors) -> None:
    """
    Connect sensor events to commands.
    """
    # ***
    # FOR YOU (S.7)

    # <your code here>

    # ***
    pass


class SensorsRobot(commands2.TimedCommandRobot):
    """
    Reads a breakbeam and an encoder, and shows them on the dashboard.
    """

    def robotInit(self):
        self.sensors = Sensors()
        configure_bindings(self.sensors)

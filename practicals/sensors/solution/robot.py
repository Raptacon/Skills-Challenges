import commands2
import commands2.button

from subsystems.sensors import Sensors


def configure_bindings(sensors: Sensors) -> None:
    """
    Connect sensor events to commands.
    """
    # S.7 - every time a piece breaks the beam, start measuring distance from zero
    commands2.button.Trigger(sensors.is_beam_broken).onTrue(
        commands2.InstantCommand(sensors.reset_distance)
    )


class SensorsRobot(commands2.TimedCommandRobot):
    """
    Reads a breakbeam and an encoder, and shows them on the dashboard.
    """

    def robotInit(self):
        self.sensors = Sensors()
        configure_bindings(self.sensors)

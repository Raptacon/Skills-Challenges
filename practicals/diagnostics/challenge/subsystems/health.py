import commands2
import wpilib
from wpimath.filter import Debouncer

import constants


class Health(commands2.Subsystem):
    """
    How the robot's power is doing: battery voltage, current draw, and warnings
    the drive team sees on the dashboard.
    """

    def __init__(self):
        super().__init__()
        self.power = wpilib.PowerDistribution(constants.POWER_DISTRIBUTION_CAN_ID, constants.POWER_DISTRIBUTION_TYPE)

        # FOR YOU (D.2) - a Debouncer that turns True only once its input has been True for LOW_BATTERY_SECONDS
        self.low_debouncer = None
        self.low = False

        self.low_battery_alert = wpilib.Alert("Battery low - swap it before the next match", wpilib.Alert.AlertType.kWarning)
        self.brownout_alert = wpilib.Alert("Brownout - the robot cut motor power", wpilib.Alert.AlertType.kError)

    def battery_voltage(self) -> float:
        # FOR YOU (D.1) - what the robot controller measures at its power input
        return 0.0

    def total_current(self) -> float:
        return self.power.getTotalCurrent()

    def busiest_channel(self) -> tuple[int, float]:
        # FOR YOU (D.3) - the channel drawing the most current, and its amps
        return 0, 0.0

    def periodic(self) -> None:
        # FOR YOU (D.2) - feed the debouncer once a loop, and keep its answer in self.low

        # FOR YOU (D.4) - the dashboard values, and turn each alert on or off
        pass

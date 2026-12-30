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

        # D.2 - True only once the voltage has stayed low for LOW_BATTERY_SECONDS
        self.low_debouncer = Debouncer(constants.LOW_BATTERY_SECONDS, Debouncer.DebounceType.kRising)
        self.low = False

        self.low_battery_alert = wpilib.Alert("Battery low - swap it before the next match", wpilib.Alert.AlertType.kWarning)
        self.brownout_alert = wpilib.Alert("Brownout - the robot cut motor power", wpilib.Alert.AlertType.kError)

    def battery_voltage(self) -> float:
        # D.1 - what the robot controller measures at its power input
        return wpilib.RobotController.getBatteryVoltage()

    def total_current(self) -> float:
        return self.power.getTotalCurrent()

    def busiest_channel(self) -> tuple[int, float]:
        # D.3 - the channel drawing the most current, and its amps
        currents = self.power.getAllCurrents()
        channel = max(range(len(currents)), key=lambda c: currents[c])
        return channel, currents[channel]

    def periodic(self) -> None:
        # D.2 - feed the debouncer once a loop
        self.low = self.low_debouncer.calculate(self.battery_voltage() < constants.LOW_BATTERY_VOLTS)

        # D.4
        channel, amps = self.busiest_channel()
        wpilib.SmartDashboard.putNumber("Health/Battery (V)", self.battery_voltage())
        wpilib.SmartDashboard.putNumber("Health/Total current (A)", self.total_current())
        wpilib.SmartDashboard.putString("Health/Busiest channel", f"{channel}: {amps:.1f} A")
        self.low_battery_alert.set(self.low)
        self.brownout_alert.set(wpilib.RobotController.isBrownedOut())

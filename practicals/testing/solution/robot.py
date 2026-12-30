import wpilib

from controls import deadband
from elevator import Elevator
from units import inches_to_meters


class TestingRobot(wpilib.TimedRobot):
    """
    A driver's stick through a deadband, and an elevator goal set from the
    operator's buttons. Nothing moves: the values go to the dashboard.
    """

    def robotInit(self):
        self.driver = wpilib.XboxController(0)
        self.elevator = Elevator()

    def teleopPeriodic(self):
        wpilib.SmartDashboard.putNumber("Drive/Forward", deadband(-self.driver.getLeftY()))
        if self.driver.getAButtonPressed():
            self.elevator.set_goal(inches_to_meters(12))   # the low scoring height, from the CAD
        if self.driver.getYButtonPressed():
            self.elevator.set_goal(inches_to_meters(46))   # the high scoring height
        wpilib.SmartDashboard.putNumber("Elevator/Goal (m)", self.elevator.goal)

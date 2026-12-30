import commands2
import commands2.button
from wpimath import applyDeadband

import constants
from subsystems.drivetrain import Drivetrain


def stick(axis):
    """A stick axis as a supplier: forward and right are positive, and small values count as zero."""
    return lambda: applyDeadband(axis(), constants.DEADBAND)


def configure_bindings(drivetrain: Drivetrain,
                       driver: commands2.button.CommandXboxController,
                       operator: commands2.button.CommandXboxController) -> None:
    """
    Driver: arcade drive, Y toggles tank drive, right trigger for precision.
    Operator: D-pad up and down nudge the robot.
    """
    # ***
    # FOR YOU (K.2)

    # <your code here>

    # ***

    # ***
    # FOR YOU (K.3)

    # <your code here>

    # ***

    # ***
    # FOR YOU (K.4)

    # <your code here>

    # ***

    # ***
    # FOR YOU (K.5)

    # <your code here>

    # ***
    pass


class ControlsRobot(commands2.TimedCommandRobot):
    """
    Greenbot with a driver and an operator controller.
    """

    def robotInit(self):
        self.drivetrain = Drivetrain()
        self.driver = commands2.button.CommandXboxController(constants.DRIVER_PORT)
        self.operator = commands2.button.CommandXboxController(constants.OPERATOR_PORT)
        configure_bindings(self.drivetrain, self.driver, self.operator)

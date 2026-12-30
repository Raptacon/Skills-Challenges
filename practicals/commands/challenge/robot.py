import commands2
import commands2.button
import wpilib
from wpimath import applyDeadband

import constants
from subsystems.drivetrain import Drivetrain


def configure_bindings(drivetrain: Drivetrain, controller: commands2.button.CommandXboxController) -> None:
    """
    The same controls as old_robot.py, as commands and triggers.
    """
    def stick(axis):
        # Pushing a stick forward reads negative, so flip it; ignore small values
        return lambda: applyDeadband(-axis(), constants.DEADBAND)

    # ***
    # FOR YOU (C.2)

    # <your code here>

    # ***

    # ***
    # FOR YOU (C.3)

    # <your code here>

    # ***

    # ***
    # FOR YOU (C.7)

    # <your code here>

    # ***
    pass


def square_auto(drivetrain: Drivetrain) -> commands2.Command:
    # ***
    # FOR YOU (C.6)

    return None

    # ***


def wait_then_drive_auto(drivetrain: Drivetrain) -> commands2.Command:
    # ***
    # FOR YOU (C.6)

    return None

    # ***


def make_auto_chooser(drivetrain: Drivetrain) -> wpilib.SendableChooser:
    # ***
    # FOR YOU (C.6)

    return wpilib.SendableChooser()

    # ***


class CommandsRobot(commands2.TimedCommandRobot):
    """
    Greenbot, command-based.
    """

    def robotInit(self):
        self.drivetrain = Drivetrain()
        self.controller = commands2.button.CommandXboxController(0)
        configure_bindings(self.drivetrain, self.controller)
        self.auto_chooser = make_auto_chooser(self.drivetrain)
        self.auto = None

    def autonomousInit(self):
        self.auto = self.auto_chooser.getSelected()
        if self.auto is not None:
            self.auto.schedule()

    def teleopInit(self):
        if self.auto is not None:
            self.auto.cancel()

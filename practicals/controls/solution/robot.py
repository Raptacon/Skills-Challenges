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
    forward = stick(lambda: -driver.getLeftY())   # pushing a stick forward reads negative
    turn = stick(driver.getRightX)

    # K.2 - arcade drive by default: left stick forward/back, right stick turns
    drivetrain.setDefaultCommand(
        drivetrain.arcade_drive_command(forward, turn).withName("Arcade"))

    # K.3 - Y switches to tank drive, and Y again switches back
    driver.y().toggleOnTrue(drivetrain.tank_drive_command(
        stick(lambda: -driver.getLeftY()), stick(lambda: -driver.getRightY())).withName("Tank"))

    # K.4 - precision mode while the right trigger is pulled past halfway
    driver.rightTrigger(constants.TRIGGER_THRESHOLD).whileTrue(drivetrain.arcade_drive_command(
        lambda: forward() * constants.PRECISION_SCALE,
        lambda: turn() * constants.PRECISION_SCALE).withName("Precision"))

    # K.5 - the operator's D-pad nudges the robot forward or back
    operator.povUp().onTrue(drivetrain.drive_for_command(constants.NUDGE_SPEED, constants.NUDGE_SECONDS))
    operator.povDown().onTrue(drivetrain.drive_for_command(-constants.NUDGE_SPEED, constants.NUDGE_SECONDS))


class ControlsRobot(commands2.TimedCommandRobot):
    """
    Greenbot with a driver and an operator controller.
    """

    def robotInit(self):
        self.drivetrain = Drivetrain()
        self.driver = commands2.button.CommandXboxController(constants.DRIVER_PORT)
        self.operator = commands2.button.CommandXboxController(constants.OPERATOR_PORT)
        configure_bindings(self.drivetrain, self.driver, self.operator)

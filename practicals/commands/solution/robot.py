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

    # C.2 - tank drive whenever nothing else is using the drivetrain
    drivetrain.setDefaultCommand(
        drivetrain.tank_drive_command(stick(controller.getLeftY), stick(controller.getRightY)))

    # C.3 - slow mode while the right bumper is held
    controller.rightBumper().whileTrue(drivetrain.tank_drive_command(
        lambda: stick(controller.getLeftY)() * constants.SLOW_SCALE,
        lambda: stick(controller.getRightY)() * constants.SLOW_SCALE))

    # C.7 - B stops whatever the drivetrain is doing
    controller.b().onTrue(drivetrain.stop_command())


def square_auto(drivetrain: Drivetrain) -> commands2.Command:
    # C.6 - drive a square: four times, drive 1 s then turn 0.5 s
    sides = [drivetrain.drive_for_command(constants.AUTO_SPEED, 1).andThen(
                 drivetrain.turn_for_command(constants.AUTO_SPEED, 0.5)) for _ in range(4)]
    return commands2.cmd.sequence(*sides)


def wait_then_drive_auto(drivetrain: Drivetrain) -> commands2.Command:
    # C.6 - wait 2 s for a partner robot to get clear, then drive 1.5 s
    return commands2.cmd.waitSeconds(2).andThen(drivetrain.drive_for_command(constants.AUTO_SPEED, 1.5))


def make_auto_chooser(drivetrain: Drivetrain) -> wpilib.SendableChooser:
    # C.6 - the drive team picks the auto on the dashboard
    chooser = wpilib.SendableChooser()
    chooser.setDefaultOption("Wait then drive", wait_then_drive_auto(drivetrain))
    chooser.addOption("Square", square_auto(drivetrain))
    wpilib.SmartDashboard.putData("Auto", chooser)
    return chooser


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

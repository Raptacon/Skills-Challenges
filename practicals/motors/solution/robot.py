import commands2
import commands2.button

import constants
from subsystems.motors import Motors


def configure_bindings(motors: Motors, controller: commands2.button.CommandXboxController) -> None:
    """
    A and B move the motor between two positions; it stops when nothing else is running.
    """
    motors.setDefaultCommand(motors.run(motors.stop))
    controller.a().onTrue(motors.move_to_command(0))
    controller.b().onTrue(motors.move_to_command(5))


class MotorsRobot(commands2.TimedCommandRobot):
    """
    Two TalonFX motors on labbot: a leader and a follower.
    """

    def robotInit(self):
        self.motors = Motors()
        self.controller = commands2.button.CommandXboxController(0)
        configure_bindings(self.motors, self.controller)

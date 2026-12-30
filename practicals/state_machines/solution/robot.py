import commands2
import commands2.button
import wpilib

import constants
from state_machine import IntakeStateMachine
from subsystems.intake import Intake
from subsystems.leds import Leds


def configure_bindings(machine: IntakeStateMachine) -> None:
    # SM.7 - run the machine while Teleop is enabled
    commands2.button.Trigger(wpilib.DriverStation.isTeleopEnabled).whileTrue(machine.command())


class StateMachineRobot(commands2.TimedCommandRobot):
    """
    Labbot's intake, breakbeam and LEDs, run by a state machine in Teleop.
    """

    def robotInit(self):
        self.intake = Intake()
        self.leds = Leds()
        self.operator = wpilib.XboxController(constants.OPERATOR_PORT)
        self.machine = IntakeStateMachine(
            self.intake, self.leds, self.operator.getAButton, self.operator.getBButton
        )
        configure_bindings(self.machine)

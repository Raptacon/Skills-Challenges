import commands2
import wpilib
from phoenix6 import controls, hardware

import constants


class Intake(commands2.Subsystem):
    """
    A roller that pulls game pieces in or pushes them out, and a breakbeam that
    sees a piece once it's inside.
    """

    def __init__(self):
        super().__init__()
        self.motor = hardware.TalonFX(constants.INTAKE_CAN_ID)
        self.breakbeam = wpilib.DigitalInput(constants.BREAKBEAM_DIO)
        # What the intake was last told to do, -1 to 1 - for the dashboard and the checks
        self.output = 0.0

    def has_piece(self) -> bool:
        # SM.1 - the receiver reads True while it can see the emitter
        return not self.breakbeam.get()

    def set(self, speed: float) -> None:
        self.output = speed
        self.motor.set_control(controls.DutyCycleOut(speed))

    def stop(self) -> None:
        self.output = 0.0
        self.motor.set_control(controls.NeutralOut())

    def run_command(self, speed: float) -> commands2.Command:
        """Run at `speed` until the command ends or is interrupted, then stop. Never ends by itself."""
        return self.startEnd(lambda: self.set(speed), self.stop)

    def periodic(self) -> None:
        wpilib.SmartDashboard.putNumber("Intake/Output", self.output)
        wpilib.SmartDashboard.putBoolean("Intake/Has piece", self.has_piece())

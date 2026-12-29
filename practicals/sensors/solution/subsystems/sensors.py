import commands2
import wpilib

import constants


class Sensors(commands2.Subsystem):
    """
    A breakbeam at the intake and an encoder on a wheel.
    Counts the game pieces that pass the beam and reports everything to the dashboard.
    """

    def __init__(self):
        super().__init__()

        # S.1
        self.breakbeam = wpilib.DigitalInput(constants.BREAKBEAM_DIO)

        # S.2
        self.encoder = wpilib.Encoder(constants.ENCODER_A_DIO, constants.ENCODER_B_DIO)
        self.encoder.setDistancePerPulse(constants.INCHES_PER_COUNT)

        self.pieces = 0
        self.was_broken = False

    def is_beam_broken(self) -> bool:
        # S.3 - the receiver reads True while it can see the emitter
        return not self.breakbeam.get()

    def get_distance(self) -> float:
        # S.4 - inches
        return self.encoder.getDistance()

    def reset_distance(self) -> None:
        self.encoder.reset()

    def periodic(self) -> None:
        # S.5 - count once per piece: only when the beam goes from clear to broken
        broken = self.is_beam_broken()
        if broken and not self.was_broken:
            self.pieces += 1
        self.was_broken = broken

        # S.6
        wpilib.SmartDashboard.putBoolean("Sensors/Beam broken", broken)
        wpilib.SmartDashboard.putNumber("Sensors/Distance (in)", self.get_distance())
        wpilib.SmartDashboard.putNumber("Sensors/Pieces", self.pieces)

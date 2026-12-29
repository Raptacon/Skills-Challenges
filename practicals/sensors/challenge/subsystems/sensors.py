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

        # ***
        # FOR YOU (S.1)

        self.breakbeam = None

        # ***

        # ***
        # FOR YOU (S.2)

        self.encoder = None

        # ***

        self.pieces = 0
        self.was_broken = False

    def is_beam_broken(self) -> bool:
        # ***
        # FOR YOU (S.3)

        return False

        # ***

    def get_distance(self) -> float:
        # ***
        # FOR YOU (S.4)

        return 0.0

        # ***

    def reset_distance(self) -> None:
        if self.encoder is not None:
            self.encoder.reset()

    def periodic(self) -> None:
        # ***
        # FOR YOU (S.5)

        # <your code here>

        # ***

        # ***
        # FOR YOU (S.6)

        # <your code here>

        # ***
        pass

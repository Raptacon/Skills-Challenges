"""
The intake's state machine. Each state is a command: it runs the state's
actions until one of its exits happens, and the exit says which state is next.

    EMPTY ---(hold A)---> INTAKING ---(beam broken)---> HOLDING ---(press B)---> EJECTING
      ^                       |                            |                        |
      +----(3 s, no piece)----+                            |                        |
      +-----------------(beam clear: the piece fell out)---+                        |
      +---------------------------(beam clear, then 0.25 s)-------------------------+
"""
import enum

import commands2
import wpilib

import constants
from subsystems.intake import Intake
from subsystems.leds import Leds


class State(enum.Enum):
    EMPTY = "Empty"
    INTAKING = "Intaking"
    HOLDING = "Holding"
    EJECTING = "Ejecting"


class IntakeStateMachine:
    def __init__(self, intake: Intake, leds: Leds, want_intake, want_eject):
        """
        `want_intake` and `want_eject` are functions that return True while the
        operator asks for that (a button, in robot.py).
        """
        self.intake = intake
        self.leds = leds
        self.want_intake = want_intake
        self.want_eject = want_eject
        self.state = State.EMPTY

    def set_state(self, state: State) -> None:
        self.state = state
        wpilib.SmartDashboard.putString("Intake/State", state.value)

    def go(self, state: State) -> commands2.Command:
        """A command that moves the machine to `state`."""
        return commands2.cmd.runOnce(lambda: self.set_state(state))

    def actions(self, speed: float, color) -> commands2.Command:
        """Run the intake at `speed` and show `color`. Never ends by itself."""
        return commands2.cmd.parallel(self.intake.run_command(speed), self.leds.show(color))

    def state_command(self, state: State) -> commands2.Command:
        """The command for one state: its actions, raced against its exits."""
        if state == State.EMPTY:
            # Done for you - the pattern for every state
            return commands2.cmd.race(
                self.actions(0.0, constants.EMPTY_COLOR),
                commands2.cmd.waitUntil(self.want_intake).andThen(self.go(State.INTAKING)),
            )
        if state == State.INTAKING:
            # SM.3
            return commands2.cmd.race(
                self.actions(constants.INTAKE_SPEED, constants.INTAKING_COLOR),
                commands2.cmd.waitUntil(self.intake.has_piece).andThen(self.go(State.HOLDING)),
                commands2.cmd.waitSeconds(constants.INTAKE_TIMEOUT).andThen(self.go(State.EMPTY)),
            )
        if state == State.HOLDING:
            # SM.4
            return commands2.cmd.race(
                self.actions(0.0, constants.HOLDING_COLOR),
                commands2.cmd.waitUntil(self.want_eject).andThen(self.go(State.EJECTING)),
                commands2.cmd.waitUntil(lambda: not self.intake.has_piece()).andThen(self.go(State.EMPTY)),
            )
        if state == State.EJECTING:
            # SM.5
            return commands2.cmd.race(
                self.actions(constants.EJECT_SPEED, constants.EJECTING_COLOR),
                commands2.cmd.waitUntil(lambda: not self.intake.has_piece())
                .andThen(commands2.cmd.waitSeconds(constants.EJECT_EXTRA))
                .andThen(self.go(State.EMPTY)),
            )
        raise ValueError(state)

    def start(self) -> None:
        """Pick the first state from what the beam sees."""
        # SM.6
        self.set_state(State.HOLDING if self.intake.has_piece() else State.EMPTY)

    def command(self) -> commands2.Command:
        """The whole machine: start, then run whichever state is current, over and over."""
        # SM.6
        states = {state: self.state_command(state) for state in State}
        return commands2.cmd.runOnce(self.start).andThen(
            commands2.cmd.select(states, lambda: self.state).repeatedly()
        )

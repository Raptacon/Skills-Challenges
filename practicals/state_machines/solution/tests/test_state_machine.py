"""
Checks for the state machines practical. The simulator stands in for labbot:
DIOSim sets what the breakbeam sees, XboxControllerSim presses the operator's
buttons, and AddressableLEDSim reads back what the strip shows. The robot's
clock is paused and stepped 20 ms at a time.
"""
import gc

import commands2
import pytest
import wpilib
from wpilib.simulation import (AddressableLEDSim, DIOSim, DriverStationSim, XboxControllerSim,
                               pauseTiming, resumeTiming, stepTiming)

import constants
from robot import configure_bindings
from state_machine import IntakeStateMachine, State
from subsystems.intake import Intake
from subsystems.leds import Leds


class Robot:
    """Labbot's parts, put together the way robot.py does."""

    def __init__(self):
        self.intake = Intake()
        self.leds = Leds()
        self.operator = wpilib.XboxController(constants.OPERATOR_PORT)
        self.machine = IntakeStateMachine(self.intake, self.leds, self.operator.getAButton, self.operator.getBButton)


@pytest.fixture(scope="module")
def made():
    """One robot for the whole file: labbot only has one DIO 0 and one LED strip."""
    robot = Robot()
    yield robot
    del robot
    gc.collect()


class Labbot:
    def __init__(self, robot):
        self.robot = robot
        self.beam = DIOSim(robot.intake.breakbeam)
        self.strip = AddressableLEDSim(robot.leds.strip)
        self.operator = XboxControllerSim(constants.OPERATOR_PORT)

    def piece(self, inside: bool):
        self.beam.setValue(not inside)   # the receiver reads False while the beam is blocked

    def buttons(self, a=False, b=False):
        self.operator.setAButton(a)
        self.operator.setBButton(b)
        DriverStationSim.notifyNewData()

    def run(self, seconds):
        scheduler = commands2.CommandScheduler.getInstance()
        for _ in range(round(seconds / 0.02)):
            stepTiming(0.02)
            scheduler.run()

    def color(self):
        data = self.strip.getData()
        return {(led.r, led.g, led.b) for led in data}

    def expect(self, state, speed, color, why):
        r = self.robot
        assert r.machine.state == state, f"{why}: the state is {r.machine.state}, expected {state}"
        assert r.intake.output == pytest.approx(speed, abs=0.01), \
            f"{why}: the intake is at {r.intake.output}, expected {speed} ({state})"
        assert self.color() == {color}, f"{why}: the LEDs show {self.color()}, expected {color} ({state})"


@pytest.fixture
def labbot(made):
    commands2.CommandScheduler.resetInstance()
    made.machine.state = State.EMPTY
    made.intake.stop()
    bot = Labbot(made)
    bot.piece(False)
    bot.buttons()
    DriverStationSim.setDsAttached(True)
    DriverStationSim.setAutonomous(False)
    DriverStationSim.setEnabled(False)
    DriverStationSim.notifyNewData()
    pauseTiming()
    configure_bindings(made.machine)
    yield bot
    resumeTiming()
    DriverStationSim.setEnabled(False)
    DriverStationSim.notifyNewData()
    commands2.CommandScheduler.resetInstance()


def enable(bot):
    DriverStationSim.setEnabled(True)
    DriverStationSim.notifyNewData()
    bot.run(0.1)


def test_has_piece(labbot):
    labbot.piece(False)
    assert labbot.robot.intake.has_piece() is False, "the beam is clear, but has_piece() says there's a piece"
    labbot.piece(True)
    assert labbot.robot.intake.has_piece() is True, "the beam is blocked, but has_piece() says there's no piece"


def test_set_color(labbot):
    labbot.robot.leds.set_color((12, 34, 56))
    assert labbot.color() == {(12, 34, 56)}, \
        f"set_color((12, 34, 56)) should color every LED and send them to the strip (SM.2) - got {labbot.color()}"


def test_starts_empty(labbot):
    enable(labbot)
    labbot.expect(State.EMPTY, 0, constants.EMPTY_COLOR, "enabled with nothing in the intake (SM.6, SM.7)")


def test_starts_holding_with_a_piece_already_in(labbot):
    labbot.piece(True)
    enable(labbot)
    labbot.expect(State.HOLDING, 0, constants.HOLDING_COLOR,
                  "enabled with a piece already in - start() should look at the beam (SM.6)")


def test_intake_a_piece(labbot):
    enable(labbot)
    labbot.buttons(a=True)
    labbot.run(0.1)
    labbot.expect(State.INTAKING, constants.INTAKE_SPEED, constants.INTAKING_COLOR, "the operator holds A (SM.3, SM.6)")
    labbot.run(0.5)
    labbot.piece(True)
    labbot.run(0.1)
    labbot.expect(State.HOLDING, 0, constants.HOLDING_COLOR, "the piece broke the beam (SM.3)")


def test_intake_gives_up(labbot):
    enable(labbot)
    labbot.buttons(a=True)
    labbot.run(0.1)
    labbot.buttons()
    labbot.run(constants.INTAKE_TIMEOUT - 0.3)
    labbot.expect(State.INTAKING, constants.INTAKE_SPEED, constants.INTAKING_COLOR,
                  "still intaking before the timeout (SM.3)")
    labbot.run(0.5)
    labbot.expect(State.EMPTY, 0, constants.EMPTY_COLOR, f"no piece in {constants.INTAKE_TIMEOUT} s (SM.3)")


def test_piece_falls_out(labbot):
    labbot.piece(True)
    enable(labbot)
    labbot.run(0.5)
    labbot.piece(False)
    labbot.run(0.1)
    labbot.expect(State.EMPTY, 0, constants.EMPTY_COLOR, "the piece fell out while holding (SM.4)")


def test_eject(labbot):
    labbot.piece(True)
    enable(labbot)
    labbot.buttons(b=True)
    labbot.run(0.1)
    labbot.buttons()
    labbot.expect(State.EJECTING, constants.EJECT_SPEED, constants.EJECTING_COLOR, "the operator pressed B (SM.4, SM.5)")
    labbot.run(0.5)
    labbot.expect(State.EJECTING, constants.EJECT_SPEED, constants.EJECTING_COLOR,
                  "the piece is still in, so keep ejecting (SM.5)")
    labbot.piece(False)
    labbot.run(constants.EJECT_EXTRA - 0.1)
    labbot.expect(State.EJECTING, constants.EJECT_SPEED, constants.EJECTING_COLOR,
                  f"keep pushing for {constants.EJECT_EXTRA} s after the beam clears (SM.5)")
    labbot.run(0.2)
    labbot.expect(State.EMPTY, 0, constants.EMPTY_COLOR, "the piece is out (SM.5)")


def test_b_does_nothing_when_empty(labbot):
    enable(labbot)
    labbot.buttons(b=True)
    labbot.run(0.2)
    labbot.expect(State.EMPTY, 0, constants.EMPTY_COLOR, "B with nothing to eject (SM.6)")


def test_round_trip_and_dashboard(labbot):
    enable(labbot)
    seen = []

    def note():
        seen.append(wpilib.SmartDashboard.getString("Intake/State", ""))

    labbot.buttons(a=True); labbot.run(0.1); note()
    labbot.piece(True); labbot.run(0.1); note()
    labbot.buttons(b=True); labbot.run(0.1); note()
    labbot.buttons(); labbot.piece(False); labbot.run(0.5); note()
    assert seen == ["Intaking", "Holding", "Ejecting", "Empty"], f"the dashboard's Intake/State went {seen}"


def test_disabled_stops_everything(labbot):
    enable(labbot)
    labbot.buttons(a=True)
    labbot.run(0.1)
    assert labbot.robot.intake.output == pytest.approx(constants.INTAKE_SPEED), "holding A should run the intake (SM.3)"
    DriverStationSim.setEnabled(False)
    DriverStationSim.notifyNewData()
    labbot.run(0.1)
    assert labbot.robot.intake.output == 0, "disabling should stop the intake (SM.7)"

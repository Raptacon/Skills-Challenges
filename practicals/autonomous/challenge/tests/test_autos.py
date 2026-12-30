"""
Checks for the autonomous practical. Each routine runs on the robot's clock,
paused and stepped 20 ms at a time, and the checks look at what the drivetrain
and intake were told to do at points along the way.
"""
import commands2
import pytest
from wpilib.simulation import DriverStationSim, pauseTiming, resumeTiming, stepTiming

import autos
import constants
from subsystems.drivetrain import Drivetrain
from subsystems.intake import Intake

SPEED = constants.AUTO_SPEED
TURN = constants.TURN_AROUND_SECONDS


@pytest.fixture(scope="module")
def made():
    return Drivetrain(), Intake()


@pytest.fixture
def robot(made):
    drivetrain, intake = made
    commands2.CommandScheduler.resetInstance()
    drivetrain.stop()
    intake.stop()
    DriverStationSim.setDsAttached(True)
    DriverStationSim.setAutonomous(True)
    DriverStationSim.setEnabled(True)
    DriverStationSim.notifyNewData()
    pauseTiming()
    yield drivetrain, intake
    resumeTiming()
    DriverStationSim.setEnabled(False)
    DriverStationSim.notifyNewData()
    commands2.CommandScheduler.resetInstance()


class Run:
    """Schedule a command, then step the clock and look at the robot."""

    def __init__(self, command, drivetrain, intake, step):
        assert command is not None, f"write {step} first - it returned None"
        self.command, self.drivetrain, self.intake, self.step = command, drivetrain, intake, step
        self.t = 0.0
        command.schedule()

    def to(self, t):
        scheduler = commands2.CommandScheduler.getInstance()
        while self.t < t - 1e-6:
            stepTiming(0.02)
            scheduler.run()
            self.t += 0.02
        return self

    def expect(self, t, drive, intake, why):
        self.to(t)
        assert self.drivetrain.output == pytest.approx(drive, abs=0.01) and \
            self.intake.output == pytest.approx(intake, abs=0.01), \
            f"at {t} s: {why} - drive {self.drivetrain.output}, intake {self.intake.output} ({self.step})"
        return self

    def done(self, t):
        self.to(t)
        assert not self.command.isScheduled(), f"the routine should be over by {t} s ({self.step})"
        return self


def test_score_and_leave(robot):
    drivetrain, intake = robot
    (Run(autos.score_and_leave(drivetrain, intake), drivetrain, intake, "A.1")
     .expect(0.5, (0, 0), constants.EJECT_SPEED, "eject first, without moving")
     .expect(2.0, (-SPEED, -SPEED), 0, "then back away, with the intake stopped")
     .done(3.2)
     .expect(3.2, (0, 0), 0, "and everything stopped at the end"))


def test_drive_and_intake(robot):
    drivetrain, intake = robot
    run = Run(autos.drive_and_intake(drivetrain, intake, 1.5), drivetrain, intake, "A.2")
    run.expect(0.5, (SPEED, SPEED), constants.INTAKE_SPEED, "drive forward with the intake running")
    run.done(1.7).expect(1.7, (0, 0), 0, "the intake stops when the drive ends")


def test_turn_around_and_wait(robot):
    drivetrain, intake = robot
    run = Run(autos.turn_around_and_wait(drivetrain, 2.0), drivetrain, intake, "A.3")
    run.expect(0.5, (SPEED, -SPEED), 0, "turn while waiting")
    run.expect(TURN + 0.2, (0, 0), 0, "the turn finishes first and stops")
    run.to(1.9)
    assert run.command.isScheduled(), "the routine waits for the slower of the two (A.3)"
    run.done(2.2)


def test_two_piece(robot):
    drivetrain, intake = robot
    run = Run(autos.two_piece(drivetrain, intake), drivetrain, intake, "A.4")
    run.expect(0.5, (0, 0), constants.EJECT_SPEED, "eject the preload")
    run.expect(1.5, (SPEED, -SPEED), 0, "turn around while waiting")
    run.expect(3.5, (SPEED, SPEED), constants.INTAKE_SPEED, "drive and intake")
    run.expect(5.0 + TURN / 2, (SPEED, -SPEED), 0, "turn back")
    run.expect(5.0 + TURN + 1.0, (SPEED, SPEED), 0, "drive back")
    run.expect(7.0 + TURN + 0.5, (0, 0), constants.EJECT_SPEED, "eject the second piece")
    run.done(8.0 + TURN + 0.2)


def test_chooser_defaults_to_do_nothing(robot):
    drivetrain, intake = robot
    chooser = autos.make_auto_chooser(drivetrain, intake)
    assert chooser is not None, "make_auto_chooser() should return a SendableChooser (A.5)"
    selected = chooser.getSelected()
    assert selected is not None, "give the chooser a default (A.5)"
    run = Run(selected, drivetrain, intake, "A.5")
    run.to(1.0)
    assert drivetrain.output == (0, 0) and intake.output == 0, "the default auto shouldn't move anything (A.5)"


def test_auto_stops_at_the_end_of_the_period(robot):
    drivetrain, intake = robot
    endless = drivetrain.run(lambda: drivetrain.drive(SPEED, SPEED))

    class Chooser:
        def getSelected(self):
            return endless

    command = autos.get_autonomous_command(Chooser())
    run = Run(command, drivetrain, intake, "A.6")
    run.to(constants.AUTO_PERIOD_SECONDS - 1)
    assert command.isScheduled(), "the auto should run for the whole period (A.6)"
    run.done(constants.AUTO_PERIOD_SECONDS + 0.1)

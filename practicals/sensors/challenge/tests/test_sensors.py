"""
Checks for the sensors practical. The simulator stands in for the wiring:
DIOSim sets what the breakbeam reads, and EncoderSim sets the encoder's count.
"""
import gc

import commands2
import pytest
import wpilib
import wpilib.simulation

import constants
from robot import configure_bindings
from subsystems.sensors import Sensors


@pytest.fixture(scope="module")
def made():
    """
    One Sensors for the whole file: the robot controller only has one DIO 0.
    """
    s = Sensors()
    yield s
    del s
    gc.collect()  # RobotPy frees the DIO channels once nothing refers to them


@pytest.fixture
def sensors(made):
    s = made
    if s.breakbeam is None:
        pytest.fail("create the breakbeam first (S.1)")
    if s.encoder is None:
        pytest.fail("create the encoder first (S.2)")
    commands2.CommandScheduler.resetInstance()
    beam = wpilib.simulation.DIOSim(s.breakbeam)
    encoder = wpilib.simulation.EncoderSim(s.encoder)
    beam.setValue(True)  # nothing in the beam
    encoder.setCount(0)
    s.pieces = 0
    s.was_broken = False
    yield s, beam, encoder
    commands2.CommandScheduler.resetInstance()
    wpilib.simulation.DriverStationSim.setEnabled(False)
    wpilib.simulation.DriverStationSim.notifyNewData()


def dashboard(key):
    return wpilib.SmartDashboard.getEntry(f"Sensors/{key}").getValue().value()


def test_breakbeam_reads_broken_when_blocked(sensors):
    s, beam, _ = sensors
    assert s.is_beam_broken() is False, "the beam is clear, but is_beam_broken() says broken"
    beam.setValue(False)
    assert s.is_beam_broken() is True, "the beam is blocked, but is_beam_broken() says clear"


def test_distance_is_in_inches(sensors):
    s, _, encoder = sensors
    encoder.setCount(constants.ENCODER_COUNTS_PER_REV)  # one full turn of the wheel
    assert s.get_distance() == pytest.approx(18.85, abs=0.01), \
        "one turn of a 6 inch wheel is about 18.85 inches - check the distance per pulse"


def test_counts_each_piece_once(sensors):
    s, beam, _ = sensors
    for _ in range(3):
        beam.setValue(False)
        for _ in range(10):  # a piece takes several loops to pass the beam
            s.periodic()
        beam.setValue(True)
        for _ in range(10):
            s.periodic()
    assert s.pieces == 3, f"3 pieces went past the beam, but pieces is {s.pieces}"


def test_dashboard(sensors):
    s, beam, encoder = sensors
    beam.setValue(False)
    encoder.setCount(constants.ENCODER_COUNTS_PER_REV)
    s.periodic()
    assert dashboard("Beam broken") is True
    assert dashboard("Distance (in)") == pytest.approx(18.85, abs=0.01)
    assert dashboard("Pieces") == 1


def test_breaking_the_beam_resets_distance(sensors):
    s, beam, encoder = sensors
    configure_bindings(s)
    wpilib.simulation.DriverStationSim.setEnabled(True)  # commands only run while enabled
    wpilib.simulation.DriverStationSim.notifyNewData()
    scheduler = commands2.CommandScheduler.getInstance()
    encoder.setCount(4096)
    scheduler.run()
    assert s.get_distance() > 0
    beam.setValue(False)
    scheduler.run()
    assert s.get_distance() == pytest.approx(0), "breaking the beam should reset the distance to 0"

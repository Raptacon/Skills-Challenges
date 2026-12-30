"""
Checks for the diagnostics practical. RoboRioSim sets the battery voltage the
robot controller measures, and PowerDistributionSim sets each channel's current.
The robot's clock is paused and stepped 20 ms at a time.
"""
import gc

import pytest
import wpilib
from wpilib.simulation import PowerDistributionSim, RoboRioSim, pauseTiming, resumeTiming, stepTiming

import constants
from subsystems.health import Health


@pytest.fixture(scope="module")
def made():
    """One Health for the whole file: there's only one power distribution on the bus."""
    h = Health()
    yield h
    del h
    gc.collect()


@pytest.fixture
def health(made):
    power = PowerDistributionSim(made.power)
    for channel in range(made.power.getNumChannels()):
        power.setCurrent(channel, 0.0)
    RoboRioSim.setVInVoltage(12.5)
    pauseTiming()
    run(made, 2.0)   # settle on a good battery
    yield made, power
    resumeTiming()
    RoboRioSim.setVInVoltage(12.0)


def run(health, seconds):
    for _ in range(round(seconds / 0.02)):
        stepTiming(0.02)
        health.periodic()


def dashboard(key):
    return wpilib.SmartDashboard.getEntry(f"Health/{key}").getValue().value()


def test_battery_voltage(health):
    h, _ = health
    RoboRioSim.setVInVoltage(11.8)
    assert h.battery_voltage() == pytest.approx(11.8, abs=0.01), "battery_voltage() should read the robot controller's input (D.1)"


def test_busiest_channel(health):
    h, power = health
    power.setCurrent(3, 12.0)
    power.setCurrent(7, 41.5)
    power.setCurrent(12, 20.0)
    channel, amps = h.busiest_channel()
    assert channel == 7 and amps == pytest.approx(41.5), f"channel 7 draws the most (41.5 A), got {channel}: {amps} (D.3)"


def test_short_dip_is_not_low(health):
    h, _ = health
    RoboRioSim.setVInVoltage(10.5)       # a motor starting
    run(h, constants.LOW_BATTERY_SECONDS / 2)
    RoboRioSim.setVInVoltage(12.4)
    run(h, 0.2)
    assert not h.low, "a short dip under load is normal - only a sag that lasts is a low battery (D.2)"
    assert not h.low_battery_alert.get()


def test_lasting_sag_is_low(health):
    h, _ = health
    RoboRioSim.setVInVoltage(11.2)
    run(h, constants.LOW_BATTERY_SECONDS - 0.2)
    assert not h.low, f"not low yet: under {constants.LOW_BATTERY_VOLTS} V for less than {constants.LOW_BATTERY_SECONDS} s (D.2)"
    run(h, 0.4)
    assert h.low, f"under {constants.LOW_BATTERY_VOLTS} V for over {constants.LOW_BATTERY_SECONDS} s should be low (D.2)"
    assert h.low_battery_alert.get(), "the low battery alert should be on (D.4)"
    RoboRioSim.setVInVoltage(12.6)
    run(h, 0.1)
    assert not h.low_battery_alert.get(), "a fresh battery should clear the alert (D.2, D.4)"


def test_dashboard(health):
    h, power = health
    RoboRioSim.setVInVoltage(12.2)
    power.setCurrent(4, 30.0)
    power.setCurrent(9, 5.0)
    run(h, 0.1)
    assert dashboard("Battery (V)") == pytest.approx(12.2, abs=0.01), "Health/Battery (V) (D.4)"
    assert dashboard("Total current (A)") == pytest.approx(35.0, abs=0.01), "Health/Total current (A) (D.4)"
    assert dashboard("Busiest channel") == "4: 30.0 A", "Health/Busiest channel (D.4)"

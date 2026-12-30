"""
Tests for controls.deadband.
"""
import pytest

from controls import deadband


def test_at_rest_is_zero():
    assert deadband(0.0) == 0.0


# T.2
def test_small_drift_is_zero():
    assert deadband(0.05) == 0.0
    assert deadband(-0.05) == 0.0


def test_full_stick_is_full_speed():
    assert deadband(1.0) == pytest.approx(1.0)
    assert deadband(-1.0) == pytest.approx(-1.0)


def test_scaled_outside_the_band():
    # halfway between the edge of the band (0.1) and the end (1.0) is half speed
    assert deadband(0.55) == pytest.approx(0.5)
    assert deadband(-0.55) == pytest.approx(-0.5)

"""
Tests for units.py. These came with the code.
"""
import pytest

from units import inches_to_meters, meters_to_inches


def test_one_meter_is_about_39_inches():
    assert meters_to_inches(1.0) == pytest.approx(39.37, abs=0.01)


def test_inches_to_meters():
    assert inches_to_meters(39.37) == pytest.approx(1.0, abs=0.001)


def test_there_and_back():
    assert meters_to_inches(inches_to_meters(46)) == pytest.approx(46)

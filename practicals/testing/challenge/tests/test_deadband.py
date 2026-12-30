"""
Tests for controls.deadband.
"""
import pytest

from controls import deadband


def test_at_rest_is_zero():
    assert deadband(0.0) == 0.0


# FOR YOU (T.2) - more tests: what should deadband() return for small drift,
# full stick each way, and somewhere in between?

"""
A pytest plugin for test_your_tests.py: it swaps in a broken copy of the code
before your tests load, so the checks can see whether your tests notice.

Don't read this until you're signed off: it lists the mistakes your tests have to catch.
"""
import math
import os

import controls
import elevator


def deadband_good(value, band=0.1):
    if abs(value) < band:
        return 0.0
    return math.copysign((abs(value) - band) / (1 - band), value)


DEADBANDS = {
    "good": deadband_good,
    "no deadband": lambda value, band=0.1: value,
    "always zero": lambda value, band=0.1: 0.0,
    "not scaled": lambda value, band=0.1: 0.0 if abs(value) < band else value,
    "wrong when negative": lambda value, band=0.1: 0.0 if abs(value) < band else (value - band) / (1 - band),
    "band too wide": lambda value, band=0.1: deadband_good(value, 0.3),
}


class GoodElevator:
    MIN_HEIGHT = 0.0
    MAX_HEIGHT = 1.2
    TOLERANCE = 0.02

    def __init__(self):
        self.goal = 0.0

    def set_goal(self, meters):
        self.goal = max(self.MIN_HEIGHT, min(meters, self.MAX_HEIGHT))

    def at_goal(self, position):
        return abs(position - self.goal) <= self.TOLERANCE


class NoTop(GoodElevator):
    def set_goal(self, meters):
        self.goal = max(self.MIN_HEIGHT, meters)


class NoBottom(GoodElevator):
    def set_goal(self, meters):
        self.goal = min(meters, self.MAX_HEIGHT)


class NotClamped(GoodElevator):
    def set_goal(self, meters):
        self.goal = meters


class AlwaysTop(GoodElevator):
    def set_goal(self, meters):
        self.goal = self.MAX_HEIGHT


class OneSided(GoodElevator):
    def at_goal(self, position):
        return position - self.goal <= self.TOLERANCE


class TooLoose(GoodElevator):
    def at_goal(self, position):
        return abs(position - self.goal) <= 0.2


class NeverThere(GoodElevator):
    def at_goal(self, position):
        return False


ELEVATORS = {
    "good": GoodElevator,
    "no top limit": NoTop,
    "no bottom limit": NoBottom,
    "no limits": NotClamped,
    "always the top": AlwaysTop,
    "at goal anywhere below it": OneSided,
    "tolerance too loose": TooLoose,
    "never at goal": NeverThere,
}


def pytest_configure(config):
    name = os.environ.get("PRACTICAL_MUTANT")
    if name in DEADBANDS:
        controls.deadband = DEADBANDS[name]
    if name in ELEVATORS:
        elevator.Elevator = ELEVATORS[name]

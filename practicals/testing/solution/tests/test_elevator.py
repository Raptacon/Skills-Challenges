"""
Tests for elevator.Elevator.
"""
import pytest

from elevator import Elevator


# T.3
@pytest.mark.parametrize("asked, expected", [
    (0.5, 0.5),
    (Elevator.MAX_HEIGHT, Elevator.MAX_HEIGHT),
    (5.0, Elevator.MAX_HEIGHT),      # above the top: stop at the top
    (-1.0, Elevator.MIN_HEIGHT),     # below the bottom: stop at the bottom
])
def test_goal_stays_inside_the_limits(asked, expected):
    e = Elevator()
    e.set_goal(asked)
    assert e.goal == pytest.approx(expected)


def test_at_goal_within_tolerance():
    e = Elevator()
    e.set_goal(0.5)
    assert e.at_goal(0.5)
    assert e.at_goal(0.51)
    assert e.at_goal(0.49)


def test_not_at_goal_when_far_off():
    e = Elevator()
    e.set_goal(0.5)
    assert not e.at_goal(0.6)
    assert not e.at_goal(0.4)    # below the goal counts too

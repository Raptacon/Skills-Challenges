# Testing practical

- Skill: Testing (`prog-testing`)
- You need: Debugging
- Hardware: none - this one is all in the simulator and the tests
- How to run it: [../README.md](../README.md)

## Overview

Tests are code that checks code. They run in seconds, on any laptop, without a robot, and they keep checking long after you've moved on, so a change next month that breaks this month's work gets caught before it reaches the robot. Run the tests before every push.

This project has three small pieces of robot code, and each has a bug:

- [units.py](challenge/units.py) turns inches (the field drawings and our CAD) into meters (WPILib).
- [controls.py](challenge/controls.py) has a joystick deadband.
- [elevator.py](challenge/elevator.py) keeps an elevator's goal inside its soft limits and says when the carriage has arrived.

The first bug already has a test that catches it. For the other two you write the tests, use them to find the bug, and then fix it.

Your tests get checked too. [tests/test_your_tests.py](challenge/tests/test_your_tests.py) runs your test files again against broken copies of the code. Good tests pass on correct code and fail on every broken copy. Leave that file as it is. Don't read `tests/_mutants.py` until you're signed off: it lists the mistakes your tests have to catch.

## Steps

### T.1 Read a failing test ([units.py](challenge/units.py))

- Run `python -m robotpy test`. Find the failures in [tests/test_units.py](challenge/tests/test_units.py).
- Read what each failing test expected and what it got. pytest prints both. Work out what's wrong, then fix `units.py`, not the test.

A units mix-up like this one cost NASA the Mars Climate Orbiter in 1999 (see the skill's bonus video).

### T.2 Test the deadband, then fix it ([tests/test_deadband.py](challenge/tests/test_deadband.py), [controls.py](challenge/controls.py))

Read `deadband()`'s docstring: it says what the function should do. Test that, not what the code happens to do.

- Write at least four tests in `test_deadband.py`. Cover small drift on both sides, full stick both ways, and a value between the edge of the band and the end. Work out the expected numbers by hand first.
- One of your tests should fail. That's the bug: fix `controls.py` until all your tests pass.

### T.3 Test the elevator, then fix it ([tests/test_elevator.py](challenge/tests/test_elevator.py), [elevator.py](challenge/elevator.py))

- Write at least four tests for `set_goal()` and `at_goal()`. Try goals inside the limits, at them, above the top and below the bottom. Try positions just inside the tolerance and well outside it, above and below the goal.
- Many cases with the same shape fit one test with `@pytest.mark.parametrize`: see [pytest's docs](https://docs.pytest.org/en/stable/how-to/parametrize.html).
- Find and fix the bug in `elevator.py`.

## Show it

1. `python -m robotpy test` passes, `test_your_tests.py` included.
2. Show a mentor one of your tests failing on the bug, and passing once fixed (`git stash` your fix, or undo it and redo it).
3. Run `python -m robotpy sim`, enable Teleop, and check that the deadband and the elevator goals look right on the dashboard (**NetworkTables > SmartDashboard**).

Then a mentor or programming lead asks you a few questions about how your tests work.

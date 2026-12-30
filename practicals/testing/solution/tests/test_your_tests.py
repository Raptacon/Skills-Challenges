"""
Checks on the tests you write (T.2, T.3). Each runs your test file again with a
broken copy of the code swapped in: your tests should pass on correct code and
fail on every broken copy. Leave this file as it is.
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

import _mutants

ROOT = Path(__file__).resolve().parent.parent
TESTS = ROOT / "tests"


def run(test_file, mutant):
    env = dict(os.environ, PRACTICAL_MUTANT=mutant,
               PYTHONPATH=os.pathsep.join([str(ROOT), str(TESTS), os.environ.get("PYTHONPATH", "")]))
    r = subprocess.run(
        [sys.executable, "-m", "pytest", str(TESTS / test_file), "-p", "_mutants", "-q",
         "-p", "no:cacheprovider", "-o", "addopts="],
        cwd=ROOT, env=env, capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout


def count_tests(test_file):
    _, out = run(test_file, "good")
    for line in out.splitlines():
        for word in ("passed", "failed"):
            if word in line:
                return sum(int(part.split()[0]) for part in line.split(",") if part.split()[0].isdigit())
    return 0


@pytest.mark.parametrize("test_file, step, at_least", [
    ("test_deadband.py", "T.2", 4),
    ("test_elevator.py", "T.3", 4),
])
def test_your_tests_pass_on_correct_code(test_file, step, at_least):
    code, out = run(test_file, "good")
    assert code != 5, f"{test_file} has no tests yet ({step})"
    assert code == 0, f"{test_file} fails on correct code - a test expects the wrong thing ({step}):\n{out}"
    n = count_tests(test_file)
    assert n >= at_least, f"{test_file} has {n} tests - write at least {at_least} ({step})"


@pytest.mark.parametrize("mutant", [m for m in _mutants.DEADBANDS if m != "good"])
def test_deadband_tests_catch(mutant):
    code, _ = run("test_deadband.py", mutant)
    assert code == 1, f"your deadband tests all pass on a broken deadband ({mutant}) - add a test that catches it (T.2)"


@pytest.mark.parametrize("mutant", [m for m in _mutants.ELEVATORS if m != "good"])
def test_elevator_tests_catch(mutant):
    code, _ = run("test_elevator.py", mutant)
    assert code == 1, f"your elevator tests all pass on a broken elevator ({mutant}) - add a test that catches it (T.3)"


def test_deadband_is_fixed():
    import controls
    for value in [-1.0, -0.55, -0.05, 0.0, 0.05, 0.55, 1.0]:
        assert controls.deadband(value) == pytest.approx(_mutants.deadband_good(value)), \
            f"deadband({value}) is wrong - fix controls.py (T.2)"


def test_elevator_is_fixed():
    import elevator
    for asked in [-1.0, 0.5, 5.0]:
        e, good = elevator.Elevator(), _mutants.GoodElevator()
        e.set_goal(asked)
        good.set_goal(asked)
        assert e.goal == pytest.approx(good.goal), f"set_goal({asked}) gives {e.goal} - fix elevator.py (T.3)"

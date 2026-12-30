# Testing practical - for the mentor

Sign `prog-testing` off when the student's `python -m robotpy test` passes (`test_your_tests.py` included), they show a test failing on the bug and passing once it's fixed, and they can answer two or three of these in their own words.

The bugs: `units.py` multiplies by 2.54 (centimeters) instead of 0.0254. `deadband()` gets negative values wrong (`-1` gives about `-1.22`). `set_goal()` has no bottom limit. `tests/_mutants.py` lists the broken copies their tests must catch.

## Questions

1. **In T.1, how did you know whether the code or the test was wrong?**
   The test says what the code should do: 39.37 inches is a meter. Check that against something outside the code (a ruler, the docs, a hand calculation) before changing either. Changing a test to match the code hides the bug.

2. **Why did your deadband tests need negative values?**
   The bug was only on the negative side. Tests have to cover each case the code handles differently: both signs, inside and outside the band, the edges and the ends.

3. **Why does `test_your_tests.py` run your tests against broken code?**
   A test that passes no matter what checks nothing. Breaking the code on purpose and seeing a test fail is how you know it would catch a real mistake. Professionals call it mutation testing.

4. **Where did your expected numbers come from?**
   From the docstring and a hand calculation, not from running the code and copying its answer. A test copied from the code's output tests nothing.

5. **When should you run the tests, and what happens if you push without running them?**
   Before every push. The robot code's CI runs them on each PR too, but a failing PR wastes a reviewer's time, and code that skips the tests can reach the robot.

6. **What's hard to test this way, and what do we do instead?**
   Wiring, real motors, sensor noise and timing on the real robot. The simulator and physics models cover some of it, and the rest gets checked on labbot or the robot. Unit tests keep the logic right so the robot session is about the hardware.

"""
The elevator's goal and soft limits. Done in code, before anything reaches a motor,
so a bad goal can't drive the carriage into its hard stops.
"""


class Elevator:
    MIN_HEIGHT = 0.0       # meters: the carriage resting at the bottom
    MAX_HEIGHT = 1.2       # meters: just below the top hard stop
    TOLERANCE = 0.02       # meters: close enough to count as there

    def __init__(self):
        self.goal = 0.0

    def set_goal(self, meters: float) -> None:
        """Aim for `meters`, kept inside the soft limits."""
        # T.3
        self.goal = max(self.MIN_HEIGHT, min(meters, self.MAX_HEIGHT))

    def at_goal(self, position: float) -> bool:
        """Is the carriage within TOLERANCE of the goal, above or below?"""
        return abs(position - self.goal) <= self.TOLERANCE

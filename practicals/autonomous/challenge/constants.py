"""
Greenbot's wiring and the numbers for the autonomous practical.
"""

# Greenbot's West Coast drive: four TalonFX motors on the CAN bus
LEFT_LEADER_CAN_ID = 20
LEFT_FOLLOWER_CAN_ID = 21
RIGHT_LEADER_CAN_ID = 30
RIGHT_FOLLOWER_CAN_ID = 31

# A TalonFX standing in for an intake (clamped on greenbot, or on labbot)
INTAKE_CAN_ID = 40
INTAKE_SPEED = 0.6     # positive pulls a game piece in
EJECT_SPEED = -0.8     # negative pushes it out

# Autonomous
AUTO_SPEED = 0.4
TURN_AROUND_SECONDS = 1.2   # time to turn 180 degrees at AUTO_SPEED - measure it on greenbot

# This season's autonomous period, in seconds (2026 REBUILT: 20). Check the game manual each season.
AUTO_PERIOD_SECONDS = 20

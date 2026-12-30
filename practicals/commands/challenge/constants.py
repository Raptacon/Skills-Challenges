"""
Greenbot's wiring and the numbers for the commands practical.
"""

# Greenbot's West Coast drive: four TalonFX motors on the CAN bus
LEFT_LEADER_CAN_ID = 20
LEFT_FOLLOWER_CAN_ID = 21
RIGHT_LEADER_CAN_ID = 30
RIGHT_FOLLOWER_CAN_ID = 31

# Stick values smaller than this count as zero (sticks rarely rest at exactly 0)
DEADBAND = 0.1

# Slow mode drives at this fraction of full speed
SLOW_SCALE = 0.5

# Autonomous
AUTO_SPEED = 0.4

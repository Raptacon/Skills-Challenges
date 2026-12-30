"""
Greenbot's wiring and the numbers for the controls practical.
"""

# Greenbot's West Coast drive: four TalonFX motors on the CAN bus
LEFT_LEADER_CAN_ID = 20
LEFT_FOLLOWER_CAN_ID = 21
RIGHT_LEADER_CAN_ID = 30
RIGHT_FOLLOWER_CAN_ID = 31

# Controller ports on the Driver Station
DRIVER_PORT = 0
OPERATOR_PORT = 1

# Stick values smaller than this count as zero
DEADBAND = 0.1

# A trigger pulled past this counts as pressed
TRIGGER_THRESHOLD = 0.5

# Precision mode drives at this fraction of full speed
PRECISION_SCALE = 0.4

# A D-pad nudge: this speed for this long
NUDGE_SPEED = 0.3
NUDGE_SECONDS = 0.25

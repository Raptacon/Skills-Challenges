"""
Labbot's wiring and the numbers for the motors practical.
"""

# Two TalonFX motors (Kraken X60 or Falcon 500) on labbot's CAN bus
LEADER_CAN_ID = 10
FOLLOWER_CAN_ID = 11

# The follower is mounted facing the leader, so it spins the opposite way
FOLLOWER_OPPOSED = True

# Stator current limit, amps
CURRENT_LIMIT_A = 40

# Position control: volts per rotation of error, volts per rotation/second
# (damping), and what counts as there
POSITION_KP = 2.0
POSITION_KD = 0.1
POSITION_TOLERANCE_ROT = 0.05
STOPPED_RPS = 0.5

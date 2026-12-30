"""
Greenbot's wiring and the numbers for the path following practical.
"""
import math

import navx

# Greenbot's West Coast drive: four TalonFX motors on the CAN bus, and a NavX
LEFT_LEADER_CAN_ID = 20
LEFT_FOLLOWER_CAN_ID = 21
RIGHT_LEADER_CAN_ID = 30
RIGHT_FOLLOWER_CAN_ID = 31

# How the NavX connects to the roboRIO. Greenbot's 2023 code used I2C; check the
# robot, and use kMXP_SPI if it's plugged into the MXP port.
NAVX_CONNECTION = navx.AHRS.NavXComType.kI2C

# Gearbox and wheels: measure these on greenbot
GEAR_RATIO = 8.45                     # motor turns per wheel turn
WHEEL_DIAMETER_M = 0.1524             # 6 in
METERS_PER_MOTOR_TURN = math.pi * WHEEL_DIAMETER_M / GEAR_RATIO
TRACK_WIDTH_M = 0.56                  # between the left and right wheels

# Driving a distance: output per metre of error, and what counts as there
DISTANCE_KP = 1.5
DISTANCE_TOLERANCE_M = 0.03
DISTANCE_SPEED_TOLERANCE_MPS = 0.05

# Turning: output per degree of error, and what counts as there
TURN_KP = 0.02
TURN_TOLERANCE_DEG = 2.0
TURN_SPEED_TOLERANCE_DPS = 5.0

# Holding a heading while driving straight: output per degree of drift
HEADING_KP = 0.02

# Volts per metre per second to hold a speed: a Kraken X60's free speed through
# the gearbox is about 5.7 m/s at 12 V. Find greenbot's own with SysId.
DRIVE_KV = 2.1

# Never drive faster than this in these commands
MAX_OUTPUT = 0.6

# Where the robot starts, on the field (metres, metres, degrees) - this season's
# starting line would go here
START_X = 2.0
START_Y = 4.0
START_HEADING = 0.0

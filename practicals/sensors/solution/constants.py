"""
Wiring and hardware numbers for the sensors practical.
"""
import math

# Digital inputs on the robot controller
BREAKBEAM_DIO = 0
ENCODER_A_DIO = 1
ENCODER_B_DIO = 2

# REV Through Bore encoder (2048 counts per turn) on a 6 inch wheel
ENCODER_COUNTS_PER_REV = 2048
WHEEL_DIAMETER_IN = 6.0
INCHES_PER_COUNT = math.pi * WHEEL_DIAMETER_IN / ENCODER_COUNTS_PER_REV

"""
Labbot's wiring and the numbers for the diagnostics practical.
"""
import wpilib

# The power distribution: a REV Power Distribution Hub on CAN 1.
# For a CTRE Power Distribution Panel use kCTRE and CAN 0.
POWER_DISTRIBUTION_CAN_ID = 1
POWER_DISTRIBUTION_TYPE = wpilib.PowerDistribution.ModuleType.kRev

# A battery under this many volts for this long is low: swap it before the next match.
# A short dip (a motor starting) is normal, so only a sag that lasts counts.
LOW_BATTERY_VOLTS = 11.5
LOW_BATTERY_SECONDS = 1.0

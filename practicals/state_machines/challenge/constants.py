"""
Labbot's wiring and the numbers for the state machines practical.
"""

# A breakbeam across the intake's mouth: the receiver on a digital input
BREAKBEAM_DIO = 0

# A TalonFX standing in for an intake roller
INTAKE_CAN_ID = 40
INTAKE_SPEED = 0.6     # positive pulls a game piece in
EJECT_SPEED = -0.8     # negative pushes it out

# An addressable LED strip on a PWM header
LED_PWM = 0
LED_COUNT = 20

# The operator's controller: hold A to intake, press B to eject
OPERATOR_PORT = 0

# Timing, in seconds
INTAKE_TIMEOUT = 3.0   # give up intaking if no piece arrives
EJECT_EXTRA = 0.25     # keep pushing this long after the piece clears the beam

# LED colors, (red, green, blue) from 0 to 255
EMPTY_COLOR = (0, 0, 255)        # blue
INTAKING_COLOR = (255, 160, 0)   # yellow
HOLDING_COLOR = (0, 255, 0)      # green
EJECTING_COLOR = (160, 0, 255)   # purple

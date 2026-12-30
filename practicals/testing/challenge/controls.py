"""
Helpers for driver controls.
"""
def deadband(value: float, band: float = 0.1) -> float:
    """
    A joystick never reads exactly 0 at rest. Inside the deadband (-band to band)
    return 0. Outside it, scale so the output still runs smoothly from 0 to 1
    (or 0 to -1) as the stick moves from the edge of the band to the end.
    """
    if abs(value) < band:
        return 0.0
    return (value - band) / (1 - band)

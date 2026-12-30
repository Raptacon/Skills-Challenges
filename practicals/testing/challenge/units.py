"""
Unit conversions. WPILib works in meters; the field drawings and our CAD are in inches.
"""

METERS_PER_INCH = 0.0254


def inches_to_meters(inches: float) -> float:
    return inches * 2.54


def meters_to_inches(meters: float) -> float:
    return meters / METERS_PER_INCH

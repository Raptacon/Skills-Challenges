import commands2
import wpilib

import constants


class Leds(commands2.Subsystem):
    """
    An addressable LED strip: every LED on it can be its own color.
    """

    def __init__(self):
        super().__init__()
        self.strip = wpilib.AddressableLED(constants.LED_PWM)
        self.strip.setLength(constants.LED_COUNT)
        self.buffer = [wpilib.AddressableLED.LEDData() for _ in range(constants.LED_COUNT)]
        self.strip.setData(self.buffer)
        self.strip.start()

    def set_color(self, color: tuple[int, int, int]) -> None:
        # SM.2 - color every LED in the buffer, then send the buffer to the strip
        r, g, b = color
        for led in self.buffer:
            led.setRGB(r, g, b)
        self.strip.setData(self.buffer)

    def show(self, color: tuple[int, int, int]) -> commands2.Command:
        """Show `color` for as long as the command runs. Never ends by itself."""
        return self.run(lambda: self.set_color(color))

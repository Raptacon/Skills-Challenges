"""
Greenbot the old way: one TimedRobot, with everything in the periodic methods.
It works, but every new feature makes teleopPeriodic longer, and the autonomous
is a pile of timers. Don't run this one - it's the behaviour to rebuild with
commands in robot.py and subsystems/drivetrain.py.
"""
import wpilib
from wpimath import applyDeadband

import constants
from subsystems.drivetrain import Drivetrain


class OldRobot(wpilib.TimedRobot):
    def robotInit(self):
        self.drivetrain = Drivetrain()
        self.controller = wpilib.XboxController(0)
        self.timer = wpilib.Timer()
        self.chooser = wpilib.SendableChooser()
        self.chooser.setDefaultOption("Wait then drive", "wait")
        self.chooser.addOption("Square", "square")
        wpilib.SmartDashboard.putData("Auto", self.chooser)
        self.stopped = False

    def autonomousInit(self):
        self.timer.restart()

    def autonomousPeriodic(self):
        t = self.timer.get()
        speed = constants.AUTO_SPEED
        if self.chooser.getSelected() == "wait":
            if 2 <= t < 3.5:
                self.drivetrain.drive(speed, speed)
            else:
                self.drivetrain.stop()
        else:
            # four sides: drive 1 s, then turn 0.5 s
            side = t % 1.5
            if t >= 6:
                self.drivetrain.stop()
            elif side < 1:
                self.drivetrain.drive(speed, speed)
            else:
                self.drivetrain.drive(speed, -speed)

    def teleopInit(self):
        self.stopped = False

    def teleopPeriodic(self):
        if self.controller.getBButtonPressed():
            self.stopped = True
        if self.stopped:
            # stays stopped until the sticks move again
            if abs(self.controller.getLeftY()) < constants.DEADBAND and abs(self.controller.getRightY()) < constants.DEADBAND:
                self.drivetrain.stop()
                return
            self.stopped = False
        left = applyDeadband(-self.controller.getLeftY(), constants.DEADBAND)
        right = applyDeadband(-self.controller.getRightY(), constants.DEADBAND)
        if self.controller.getRightBumper():
            left *= constants.SLOW_SCALE
            right *= constants.SLOW_SCALE
        self.drivetrain.drive(left, right)

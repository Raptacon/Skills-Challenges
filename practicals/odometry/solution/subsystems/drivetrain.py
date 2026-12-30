import commands2
import navx
import wpilib
from phoenix6 import configs, controls, hardware, signals
from wpilib.simulation import DifferentialDrivetrainSim
from wpimath.geometry import Pose2d, Rotation2d
from wpimath.kinematics import DifferentialDriveOdometry
from wpimath.system.plant import DCMotor

import constants


class Drivetrain(commands2.Subsystem):
    """
    Greenbot's West Coast drive with its encoders and NavX. The hardware, the
    measurements and the simulator are done for you; the commands that use them
    are in commands.py.
    """

    def __init__(self):
        super().__init__()
        self.left = hardware.TalonFX(constants.LEFT_LEADER_CAN_ID)
        self.right = hardware.TalonFX(constants.RIGHT_LEADER_CAN_ID)
        self.left_follower = hardware.TalonFX(constants.LEFT_FOLLOWER_CAN_ID)
        self.right_follower = hardware.TalonFX(constants.RIGHT_FOLLOWER_CAN_ID)
        for motor, inverted in ((self.left, signals.InvertedValue.COUNTER_CLOCKWISE_POSITIVE),
                                (self.right, signals.InvertedValue.CLOCKWISE_POSITIVE)):
            config = configs.TalonFXConfiguration()
            config.motor_output.inverted = inverted
            config.motor_output.neutral_mode = signals.NeutralModeValue.BRAKE
            config.current_limits.stator_current_limit = 60
            config.current_limits.stator_current_limit_enable = True
            motor.configurator.apply(config)
        self.left_follower.set_control(
            controls.Follower(constants.LEFT_LEADER_CAN_ID, signals.MotorAlignmentValue.ALIGNED))
        self.right_follower.set_control(
            controls.Follower(constants.RIGHT_LEADER_CAN_ID, signals.MotorAlignmentValue.ALIGNED))
        self.gyro = navx.AHRS(constants.NAVX_CONNECTION)

        self.output = (0.0, 0.0)

        # The simulator: greenbot's drive as physics. `battery` and `left_scale` let
        # the checks run on a tired battery, or with one side weaker than the other.
        self.battery = 12.0
        self.left_scale = 1.0
        self.sim_reset()

        # O.1 - odometry starts from the gyro and both encoders as they are now
        self.odometry = DifferentialDriveOdometry(
            self.get_rotation(), self.get_left_distance(), self.get_right_distance())

        # O.4 - the dashboard's field
        self.field = wpilib.Field2d()
        wpilib.SmartDashboard.putData("Field", self.field)

    def sim_reset(self, heading: float = 0.0) -> None:
        """Put the simulated robot back at the origin, stopped, facing `heading` degrees."""
        self.sim = DifferentialDrivetrainSim(
            DCMotor.krakenX60(2), constants.GEAR_RATIO, 4.0, 40.0,
            constants.WHEEL_DIAMETER_M / 2, constants.TRACK_WIDTH_M)
        self.sim_heading = heading

    def drive(self, left: float, right: float) -> None:
        """Run each side at an output from -1 to 1. Positive is forward."""
        self.output = (left, right)
        self.left.set_control(controls.DutyCycleOut(left))
        self.right.set_control(controls.DutyCycleOut(right))

    def stop(self) -> None:
        self.drive(0.0, 0.0)

    def get_left_distance(self) -> float:
        """Metres the left side has driven since the robot started."""
        if wpilib.RobotBase.isSimulation():
            return self.sim.getLeftPosition()
        return self.left.get_position().refresh().value * constants.METERS_PER_MOTOR_TURN

    def get_right_distance(self) -> float:
        """Metres the right side has driven since the robot started."""
        if wpilib.RobotBase.isSimulation():
            return self.sim.getRightPosition()
        return self.right.get_position().refresh().value * constants.METERS_PER_MOTOR_TURN

    def get_distance(self) -> float:
        """Metres driven forward since the robot started (the average of both sides)."""
        return (self.get_left_distance() + self.get_right_distance()) / 2

    def get_rotation(self) -> Rotation2d:
        return Rotation2d.fromDegrees(self.get_heading())

    def get_heading(self) -> float:
        """Degrees, counter-clockwise positive (WPILib's convention), -180 to 180."""
        if wpilib.RobotBase.isSimulation():
            return (self.sim.getHeading() + Rotation2d.fromDegrees(self.sim_heading)).degrees()
        # the NavX counts clockwise as positive, so flip it
        return Rotation2d.fromDegrees(-self.gyro.getAngle()).degrees()

    def get_pose(self) -> Pose2d:
        # O.2 - where odometry thinks the robot is on the field
        return self.odometry.getPose()

    def reset_pose(self, pose: Pose2d) -> None:
        # O.3 - "the robot is here now": the encoders and gyro aren't reset, odometry
        # remembers their current readings and counts from them
        self.odometry.resetPosition(self.get_rotation(), self.get_left_distance(), self.get_right_distance(), pose)

    def sim_true_offset(self) -> Pose2d:
        """How far the simulated robot has really moved since sim_reset() - for the checks."""
        return self.sim.getPose()

    def periodic(self) -> None:
        # O.2 - update odometry every loop from the gyro and both encoders
        self.odometry.update(self.get_rotation(), self.get_left_distance(), self.get_right_distance())
        # O.4
        self.field.setRobotPose(self.get_pose())
        wpilib.SmartDashboard.putNumber("Drivetrain/Distance (m)", self.get_distance())
        wpilib.SmartDashboard.putNumber("Drivetrain/Heading (deg)", self.get_heading())

    def simulationPeriodic(self) -> None:
        left, right = self.output
        self.sim.setInputs(left * self.battery * self.left_scale, right * self.battery)
        self.sim.update(0.02)

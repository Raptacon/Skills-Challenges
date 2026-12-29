import typing

import commands2
import wpilib
from phoenix6 import configs, controls, hardware, signals
from wpilib.simulation import DCMotorSim
from wpimath.system.plant import DCMotor, LinearSystemId

import constants


class Drivetrain(commands2.Subsystem):
    """
    Greenbot's West Coast drive: a leader and a follower TalonFX on each side.
    The hardware setup is done for you - the Motors practical covers it.
    """

    def __init__(self):
        super().__init__()
        self.left = hardware.TalonFX(constants.LEFT_LEADER_CAN_ID)
        self.right = hardware.TalonFX(constants.RIGHT_LEADER_CAN_ID)
        self.left_follower = hardware.TalonFX(constants.LEFT_FOLLOWER_CAN_ID)
        self.right_follower = hardware.TalonFX(constants.RIGHT_FOLLOWER_CAN_ID)

        # The two sides face each other, so the right side counts clockwise as forward
        left_config = configs.TalonFXConfiguration()
        left_config.motor_output.inverted = signals.InvertedValue.COUNTER_CLOCKWISE_POSITIVE
        right_config = configs.TalonFXConfiguration()
        right_config.motor_output.inverted = signals.InvertedValue.CLOCKWISE_POSITIVE
        for config in (left_config, right_config):
            config.motor_output.neutral_mode = signals.NeutralModeValue.BRAKE
            config.current_limits.stator_current_limit = 60
            config.current_limits.stator_current_limit_enable = True
        self.left.configurator.apply(left_config)
        self.right.configurator.apply(right_config)
        self.left_follower.set_control(
            controls.Follower(constants.LEFT_LEADER_CAN_ID, signals.MotorAlignmentValue.ALIGNED))
        self.right_follower.set_control(
            controls.Follower(constants.RIGHT_LEADER_CAN_ID, signals.MotorAlignmentValue.ALIGNED))

        # What the drivetrain was last told to do, (left, right) - for the dashboard and the checks
        self.output = (0.0, 0.0)

        # Physics for the simulator: each side spins a light load
        motor = DCMotor.krakenX60(2)
        self.sims = [(self.left, DCMotorSim(LinearSystemId.DCMotorSystem(motor, 0.001, 1.0), motor)),
                     (self.right, DCMotorSim(LinearSystemId.DCMotorSystem(motor, 0.001, 1.0), motor))]

    def drive(self, left: float, right: float) -> None:
        """Run each side at a speed from -1 to 1. Positive is forward."""
        self.output = (left, right)
        self.left.set_control(controls.DutyCycleOut(left))
        self.right.set_control(controls.DutyCycleOut(right))

    def stop(self) -> None:
        self.output = (0.0, 0.0)
        self.left.set_control(controls.NeutralOut())
        self.right.set_control(controls.NeutralOut())

    # ---- Commands

    def tank_drive_command(self, left: typing.Callable[[], float],
                           right: typing.Callable[[], float]) -> commands2.Command:
        # C.1 - read the suppliers every loop, so the command follows the sticks
        return self.run(lambda: self.drive(left(), right()))

    def drive_for_command(self, speed: float, seconds: float) -> commands2.Command:
        # C.4 - drive straight for a time, then stop
        return self.run(lambda: self.drive(speed, speed)).withTimeout(seconds).andThen(self.runOnce(self.stop))

    def turn_for_command(self, speed: float, seconds: float) -> commands2.Command:
        # C.5 - turn in place: positive turns right (left side forward, right side back)
        return self.run(lambda: self.drive(speed, -speed)).withTimeout(seconds).andThen(self.runOnce(self.stop))

    def stop_command(self) -> commands2.Command:
        return self.runOnce(self.stop)

    def periodic(self) -> None:
        wpilib.SmartDashboard.putNumberArray("Drivetrain/Output", list(self.output))

    def simulationPeriodic(self) -> None:
        for motor, sim in self.sims:
            state = motor.sim_state
            state.set_supply_voltage(wpilib.RobotController.getBatteryVoltage())
            sim.setInputVoltage(state.motor_voltage)
            sim.update(0.02)
            state.set_raw_rotor_position(sim.getAngularPositionRotations())
            state.set_rotor_velocity(sim.getAngularVelocityRPM() / 60)

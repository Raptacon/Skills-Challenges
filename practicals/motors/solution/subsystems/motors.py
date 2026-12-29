import commands2
import phoenix6
import wpilib
from phoenix6 import configs, controls, hardware, signals
from wpilib.simulation import DCMotorSim
from wpimath.system.plant import DCMotor, LinearSystemId

import constants


class Motors(commands2.Subsystem):
    """
    A leader TalonFX with a follower, on labbot.
    """

    def __init__(self):
        super().__init__()

        # M.1
        self.leader = hardware.TalonFX(constants.LEADER_CAN_ID)
        self.follower = hardware.TalonFX(constants.FOLLOWER_CAN_ID)

        # M.2 - one configuration object, applied once
        config = configs.TalonFXConfiguration()
        config.motor_output.inverted = signals.InvertedValue.CLOCKWISE_POSITIVE
        config.motor_output.neutral_mode = signals.NeutralModeValue.BRAKE
        config.current_limits.stator_current_limit = constants.CURRENT_LIMIT_A
        config.current_limits.stator_current_limit_enable = True
        config.slot0.k_p = constants.POSITION_KP
        config.slot0.k_d = constants.POSITION_KD
        self.leader.configurator.apply(config)

        # M.3
        alignment = (signals.MotorAlignmentValue.OPPOSED if constants.FOLLOWER_OPPOSED
                     else signals.MotorAlignmentValue.ALIGNED)
        self.follower.set_control(controls.Follower(constants.LEADER_CAN_ID, alignment))

        # Physics for the simulator: a motor spinning a light load
        motor = DCMotor.krakenX60(2)
        self.sim = DCMotorSim(LinearSystemId.DCMotorSystem(motor, 0.001, 1.0), motor)

    def spin(self, speed: float) -> None:
        # M.4 - speed is -1 to 1
        self.leader.set_control(controls.DutyCycleOut(speed))

    def stop(self) -> None:
        self.leader.set_control(controls.NeutralOut())

    def move_to(self, rotations: float) -> None:
        # M.5
        self.leader.set_control(controls.PositionVoltage(rotations))

    def get_position(self) -> float:
        return self.leader.get_position().refresh().value

    def get_velocity(self) -> float:
        return self.leader.get_velocity().refresh().value

    def at_position(self, rotations: float) -> bool:
        """Close to the position and nearly stopped - not just passing through it."""
        return (abs(self.get_position() - rotations) < constants.POSITION_TOLERANCE_ROT
                and abs(self.get_velocity()) < constants.STOPPED_RPS)

    def set_brake(self, brake: bool) -> None:
        # M.6 - change only the neutral mode, and keep the rest of the configuration
        self.leader.setNeutralMode(
            signals.NeutralModeValue.BRAKE if brake else signals.NeutralModeValue.COAST)

    def move_to_command(self, rotations: float) -> commands2.Command:
        # M.7
        return self.run(lambda: self.move_to(rotations)).until(lambda: self.at_position(rotations))

    def periodic(self) -> None:
        wpilib.SmartDashboard.putNumber("Motors/Position (rot)", self.get_position())

    def simulationPeriodic(self) -> None:
        sim = self.leader.sim_state
        sim.set_supply_voltage(wpilib.RobotController.getBatteryVoltage())
        self.sim.setInputVoltage(sim.motor_voltage)
        self.sim.update(0.02)
        sim.set_raw_rotor_position(self.sim.getAngularPositionRotations())
        sim.set_rotor_velocity(self.sim.getAngularVelocityRPM() / 60)

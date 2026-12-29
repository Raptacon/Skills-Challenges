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

        # ***
        # FOR YOU (M.1)

        self.leader = None
        self.follower = None

        # ***

        # ***
        # FOR YOU (M.2)

        # <your code here>

        # ***

        # ***
        # FOR YOU (M.3)

        # <your code here>

        # ***

        # Physics for the simulator: a motor spinning a light load
        motor = DCMotor.krakenX60(2)
        self.sim = DCMotorSim(LinearSystemId.DCMotorSystem(motor, 0.001, 1.0), motor)

    def spin(self, speed: float) -> None:
        # ***
        # FOR YOU (M.4) - speed is -1 to 1

        pass

        # ***

    def stop(self) -> None:
        if self.leader is not None:
            self.leader.set_control(controls.NeutralOut())

    def move_to(self, rotations: float) -> None:
        # ***
        # FOR YOU (M.5)

        pass

        # ***

    def get_position(self) -> float:
        return self.leader.get_position().refresh().value if self.leader is not None else 0.0

    def get_velocity(self) -> float:
        return self.leader.get_velocity().refresh().value if self.leader is not None else 0.0

    def at_position(self, rotations: float) -> bool:
        """Close to the position and nearly stopped - not just passing through it."""
        return (abs(self.get_position() - rotations) < constants.POSITION_TOLERANCE_ROT
                and abs(self.get_velocity()) < constants.STOPPED_RPS)

    def set_brake(self, brake: bool) -> None:
        # ***
        # FOR YOU (M.6)

        pass

        # ***

    def move_to_command(self, rotations: float) -> commands2.Command:
        # ***
        # FOR YOU (M.7)

        return commands2.InstantCommand()

        # ***

    def periodic(self) -> None:
        wpilib.SmartDashboard.putNumber("Motors/Position (rot)", self.get_position())

    def simulationPeriodic(self) -> None:
        if self.leader is None:
            return
        sim = self.leader.sim_state
        sim.set_supply_voltage(wpilib.RobotController.getBatteryVoltage())
        self.sim.setInputVoltage(sim.motor_voltage)
        self.sim.update(0.02)
        sim.set_raw_rotor_position(self.sim.getAngularPositionRotations())
        sim.set_rotor_velocity(self.sim.getAngularVelocityRPM() / 60)

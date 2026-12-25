
import numpy as np

from config import (
    DT, SIMULATION_TIME,
    KP, KI, KD,
    TARGET_ANGLE,
    DISTURBANCE_TIME,
    DISTURBANCE_ANGLE,
    MAX_TORQUE
)

from robot import Robot
from pid import PID


def run_simulation():

    # Create robot and controller
    robot = Robot()
    pid = PID(KP, KI, KD)

    # Time vector
    time = np.arange(0, SIMULATION_TIME, DT)

    # Data storage
    angles = []
    velocities = []
    torques = []

    # Simulation loop
    for t in time:

        # Inject disturbance at 5 seconds
        if np.isclose(t, DISTURBANCE_TIME):

            robot.angle += DISTURBANCE_ANGLE
            print("Disturbance injected!")

        # PID controller
        torque = pid.update(
            TARGET_ANGLE,
            robot.angle,
            robot.angular_velocity,
            DT
        )

        # Torque limitation
        torque = np.clip(torque, -MAX_TORQUE, MAX_TORQUE)

        # Update robot
        robot.update(torque, DT)

        # Store results
        angles.append(np.degrees(robot.angle))
        velocities.append(robot.angular_velocity)
        torques.append(torque)

    return {
        "time": time,
        "angle": np.array(angles),
        "velocity": np.array(velocities),
        "torque": np.array(torques)
    }

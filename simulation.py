
# import numpy as np

# from config import (
#     DT, SIMULATION_TIME,
#     KP, KI, KD,
#     TARGET_ANGLE,
#     DISTURBANCE_TIME,
#     DISTURBANCE_ANGLE,
#     MAX_TORQUE
# )

# from robot import Robot
# from pid import PID



# def run_simulation():

#     # Create robot and controller
#     robot = Robot()
#     pid = PID(KP, KI, KD)

#     # Time vector
#     time = np.arange(0, SIMULATION_TIME, DT)

#     # Data storage
#     angles = []
#     velocities = []
#     torques = []

#     # Simulation loop
#     for t in time:

#         # Inject disturbance at 5 seconds
#         if np.isclose(t, DISTURBANCE_TIME):

#             robot.angle += DISTURBANCE_ANGLE
#             print("Disturbance injected!")

#         # PID controller
#         torque = pid.update(
#             TARGET_ANGLE,
#             robot.angle,
#             robot.angular_velocity,
#             DT
#         )

#         # Torque limitation
#         torque = np.clip(torque, -MAX_TORQUE, MAX_TORQUE)

#         # Update robot
#         robot.update(torque, DT)

#         # Store results
#         angles.append(np.degrees(robot.angle))
#         velocities.append(robot.angular_velocity)
#         torques.append(torque)

#     return {
#         "time": time,
#         "angle": np.array(angles),
#         "velocity": np.array(velocities),
#         "torque": np.array(torques)
#     }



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
from lqr import LQR


def run_simulation(controller_type="PID"):

    robot = Robot()

    time = np.arange(0, SIMULATION_TIME, DT)

    # Data storage
    angles = []
    velocities = []
    torques = []

    # Controller setup
    if controller_type == "PID":

        controller = PID(KP, KI, KD)

    elif controller_type == "LQR":

        A = np.array([
            [0, 1],
            [19.62, 0]
        ])

        B = np.array([
            [0],
            [4]
        ])

        Q = np.array([
            [100, 0],
            [0, 1]
        ])

        R = np.array([[2]])

        controller = LQR(A, B, Q, R)

    else:
        raise ValueError("Unknown controller type")

    # Simulation loop
    disturbance_injected = False

    for t in time:

        # Inject disturbance only once
        if (
            not disturbance_injected
            and t >= DISTURBANCE_TIME
        ):
            robot.angle += DISTURBANCE_ANGLE
            disturbance_injected = True

           
        # Calculate controller output
        if controller_type == "PID":

            torque = controller.update(
                TARGET_ANGLE,
                robot.angle,
                robot.angular_velocity,
                DT
            )

        else:

            torque = controller.update(
                robot.angle,
                robot.angular_velocity
            )

        # Apply torque limit
        torque = np.clip(
            torque,
            -MAX_TORQUE,
            MAX_TORQUE
        )

        # Update robot
        robot.update(torque, DT)

        # Store every simulation sample
        angles.append(np.degrees(robot.angle))
        velocities.append(robot.angular_velocity)
        torques.append(torque)

    return {
        "time": time,
        "angle": np.array(angles),
        "velocity": np.array(velocities),
        "torque": np.array(torques)
    }

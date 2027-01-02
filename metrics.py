
import numpy as np

from config import (
    DISTURBANCE_TIME,
    SETTLING_BAND,
    TARGET_ANGLE
)


def calculate_metrics(results):

    time = results["time"]
    angle = results["angle"]
    torque = results["torque"]

    target = np.degrees(TARGET_ANGLE)

    # Analyse the response after disturbance
    indices = np.where(time >= DISTURBANCE_TIME)[0]

    post_time = time[indices]
    post_angle = angle[indices]
    post_torque = torque[indices]

    # Angle error
    error = post_angle - target

    # Peak angle deviation
    peak_angle = np.max(np.abs(error))

    # Settling time
    settling_time = None

    for i in range(len(post_time)):

        remaining_error = np.abs(error[i:])

        if np.all(remaining_error <= SETTLING_BAND):

            settling_time = post_time[i] - DISTURBANCE_TIME
            break

    # Integral Absolute Error (degree-seconds)
    iae = np.trapezoid(np.abs(error), post_time)

    # Integral Squared Error (degree-squared seconds)
    ise = np.trapezoid(error**2, post_time)

    # Squared torque integral (Nm² seconds)
    control_effort = np.trapezoid(post_torque**2, post_time)

    # Peak torque
    peak_torque = np.max(np.abs(post_torque))

    return {
        "settling_time": settling_time,
        "peak_angle": peak_angle,
        "peak_torque": peak_torque,
        "iae": iae,
        "ise": ise,
        "control_effort": control_effort
    }

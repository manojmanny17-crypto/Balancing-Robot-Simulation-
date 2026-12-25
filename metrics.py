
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

    # Consider data after disturbance
    indices = np.where(time >= DISTURBANCE_TIME)[0]

    start = indices[0]

    # Maximum absolute angle after disturbance
    peak_angle = np.max(np.abs(angle[indices] - np.degrees(TARGET_ANGLE)))

    # Calculate settling time
    settling_time = None

    for i in indices:

        remaining_error = np.abs(
            angle[i:] - np.degrees(TARGET_ANGLE)
        )

        if np.all(remaining_error <= SETTLING_BAND):

            settling_time = time[i] - DISTURBANCE_TIME
            break

    # Maximum control torque
    peak_torque = np.max(np.abs(torque))

    return {
        "settling_time": settling_time,
        "peak_angle": peak_angle,
        "peak_torque": peak_torque
    }
 
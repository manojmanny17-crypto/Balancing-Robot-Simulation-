
import numpy as np
import matplotlib.pyplot as plt

from config import (
    DISTURBANCE_TIME,
    SETTLING_BAND,
    TARGET_ANGLE
)


def plot_results(results, metrics, controller_name="PID"):

    time = results["time"]
    angle = results["angle"]
    velocity = results["velocity"]
    torque = results["torque"]

    target = np.degrees(TARGET_ANGLE)

    # Create one figure with three subplots
    fig, axes = plt.subplots(
        3, 1,
        figsize=(11, 9),
        sharex=True
    )

    # --------------------------------
    # 1. Robot angle
    # --------------------------------

    axes[0].plot(time, angle, label="Robot angle")

    axes[0].axhline(
        target,
        linestyle="--",
        label="Target angle"
    )

    axes[0].axhline(
        target + SETTLING_BAND,
        linestyle=":",
        label="Settling band"
    )

    axes[0].axhline(
        target - SETTLING_BAND,
        linestyle=":"
    )

    axes[0].axvline(
        DISTURBANCE_TIME,
        color="red",
        linestyle="--",
        label="Disturbance"
    )

    settling_time = metrics["settling_time"]

    if settling_time is not None:

        settling_timestamp = DISTURBANCE_TIME + settling_time

        axes[0].axvline(
            settling_timestamp,
            color="green",
            linestyle="--",
            label="Settling point"
        )

    axes[0].set_ylabel("Angle (degrees)")
    axes[0].set_title("Robot Angle Response")
    axes[0].legend()
    axes[0].grid(True)

    # --------------------------------
    # 2. Angular velocity
    # --------------------------------

    axes[1].plot(time, velocity, label="Angular velocity")

    axes[1].axvline(
        DISTURBANCE_TIME,
        color="red",
        linestyle="--"
    )

    axes[1].set_ylabel("Angular velocity (rad/s)")
    axes[1].set_title("Angular Velocity Response")
    axes[1].legend()
    axes[1].grid(True)

    # --------------------------------
    # 3. Control torque
    # --------------------------------

    axes[2].plot(time, torque, label=f"{controller_name} torque")

    axes[2].axhline(0, linestyle="--")

    axes[2].axvline(
        DISTURBANCE_TIME,
        color="red",
        linestyle="--",
        label="Disturbance"
    )

    axes[2].set_ylabel("Torque (Nm)")
    axes[2].set_xlabel("Time (seconds)")
    axes[2].set_title("PID Controller Output")
    axes[2].legend()
    axes[2].grid(True)

    # Overall figure
    fig.suptitle(
    f"Self-Balancing Robot - {controller_name} Simulation",
    fontsize=15
)

    plt.tight_layout()
    return fig

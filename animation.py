
import numpy as np
import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation, FFMpegWriter
from config import DISTURBANCE_ANGLE


def animate_comparison(
    pid_results,
    pid_metrics,
    lqr_results,
    lqr_metrics
):

    # Simulation data
    time = pid_results["time"]

    pid_angles = np.radians(pid_results["angle"])
    lqr_angles = np.radians(lqr_results["angle"])

    disturbance_deg = np.degrees(DISTURBANCE_ANGLE)

    # Robot dimensions
    wheel_radius = 0.25
    body_width = 0.45
    body_depth = 0.5
    body_height = 0.8

    # Robot chassis corners
    corners = np.array([
        [-body_width/2, -body_depth/2, 0],
        [ body_width/2, -body_depth/2, 0],
        [ body_width/2,  body_depth/2, 0],
        [-body_width/2,  body_depth/2, 0],
        [-body_width/2, -body_depth/2, body_height],
        [ body_width/2, -body_depth/2, body_height],
        [ body_width/2,  body_depth/2, body_height],
        [-body_width/2,  body_depth/2, body_height]
    ])

    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7)
    ]

    pivot = np.array([0.0, 0.0, wheel_radius])

    # Create figure with two 3D subplots
    fig = plt.figure(figsize=(15, 8))

    ax_pid = fig.add_subplot(121, projection="3d")
    ax_lqr = fig.add_subplot(122, projection="3d")

    axes = [ax_pid, ax_lqr]

    controller_data = [
        {
            "name": "PID Controller",
            "results": pid_results,
            "metrics": pid_metrics,
            "angles": pid_angles
        },
        {
            "name": "LQR Controller",
            "results": lqr_results,
            "metrics": lqr_metrics,
            "angles": lqr_angles
        }
    ]

    all_lines = []

    # Setup each robot subplot
    for ax, data in zip(axes, controller_data):

        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.5)
        ax.set_zlim(0, 2.5)

        ax.set_xlabel("Width (m)")
        ax.set_ylabel("Depth (m)")
        ax.set_zlabel("Height (m)")

        ax.set_title(data["name"], fontsize=14)

        # Draw wheels
        theta = np.linspace(0, 2 * np.pi, 40)
        T, R = np.meshgrid(
            theta,
            np.linspace(0, wheel_radius, 10)
        )

        for y_position in [-0.35, 0.35]:

            X = R * np.cos(T)
            Y = y_position + np.zeros_like(T)
            Z = R * np.sin(T) + wheel_radius

            ax.plot_surface(X, Y, Z, alpha=0.8)

        # Create chassis edges
        lines = [
            ax.plot([], [], [], linewidth=3)[0]
            for _ in edges
        ]

        all_lines.append(lines)

        # Static performance information
        metrics = data["metrics"]

        settling = metrics["settling_time"]

        settling_text = (
            f"{settling:.3f} s"
            if settling is not None
            else "Not achieved"
        )

        information = (
            f"Controller: {data['name']}\n"
            f"Settling time: {settling_text}\n"
            f"Maximum torque: {metrics['peak_torque']:.3f} Nm\n"
            f"Disturbance: {disturbance_deg:.1f}°"
        )

        ax.text2D(
            0.03,
            0.96,
            information,
            transform=ax.transAxes,
            fontsize=10,
            verticalalignment="top",
            bbox=dict(
                boxstyle="round",
                facecolor="white",
                alpha=0.8
            )
        )

    # Update both robots using the same frame
    def update(frame):

        for ax, data, lines in zip(
            axes,
            controller_data,
            all_lines
        ):

            angle = data["angles"][frame]

            rotation = np.array([
                [np.cos(angle), 0, np.sin(angle)],
                [0, 1, 0],
                [-np.sin(angle), 0, np.cos(angle)]
            ])

            rotated = (corners @ rotation.T) + pivot

            for line, (start, end) in zip(lines, edges):

                points = rotated[[start, end]]

                line.set_data(
                    points[:, 0],
                    points[:, 1]
                )

                line.set_3d_properties(points[:, 2])

            ax.set_title(
                f"{data['name']} | "
                f"Time: {time[frame]:.2f} s | "
                f"Angle: {data['results']['angle'][frame]:.2f}°"
            )

        fig.suptitle(
            "Self-Balancing Robot: PID vs LQR",
            fontsize=16
        )

        return all_lines[0] + all_lines[1]

    # Select approximately 30 frames per second
    frame_step = max(
        1,
        round(1 / (30 * (time[1] - time[0])))
    )

    frame_indices = list(range(0, len(time), frame_step))

    # Include the final simulation sample
    if frame_indices[-1] != len(time) - 1:
        frame_indices.append(len(time) - 1)

    video = FuncAnimation(
        fig,
        update,
        frames=frame_indices,
        interval=1000 / 30,
        blit=False
    )

    # Export MP4
    writer = FFMpegWriter(
        fps=30,
        bitrate=2500
    )

    filename = "robot_pid_vs_lqr.mp4"

    video.save(filename, writer=writer)

    print(f"Comparison video saved: {filename}")

    plt.show()

    return video

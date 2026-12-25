
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter


def animate_robot(results, metrics):

    time = results["time"]
    angles = np.radians(results["angle"])

    # Robot dimensions
    wheel_radius = 0.25
    body_width = 0.45
    body_depth = 0.5
    body_height = 0.8

    # Create 3D figure
    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection="3d")

    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.5, 1.5)
    ax.set_zlim(0, 2.5)

    ax.set_xlabel("Width (m)")
    ax.set_ylabel("Depth (m)")
    ax.set_zlabel("Height (m)")
    ax.set_title("Self-Balancing Robot - PID Control")

    # Draw wheels
    theta = np.linspace(0, 2 * np.pi, 40)
    T, R = np.meshgrid(theta, np.linspace(0, wheel_radius, 10))

    for y_position in [-0.35, 0.35]:
        X = R * np.cos(T)
        Y = y_position + np.zeros_like(T)
        Z = R * np.sin(T) + wheel_radius

        ax.plot_surface(X, Y, Z, alpha=0.8)

    # Define chassis corners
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

    lines = [
        ax.plot([], [], [], linewidth=3)[0]
        for _ in edges
    ]

    # Rotation pivot: wheel axle
    pivot = np.array([0.0, 0.0, wheel_radius])

    def update(frame):

        angle = angles[frame]

        # Rotation around the Y-axis
        rotation = np.array([
            [np.cos(angle), 0, np.sin(angle)],
            [0, 1, 0],
            [-np.sin(angle), 0, np.cos(angle)]
        ])

        rotated = (corners @ rotation.T) + pivot

        # Update chassis edges
        for line, (start, end) in zip(lines, edges):
            points = rotated[[start, end]]

            line.set_data(points[:, 0], points[:, 1])
            line.set_3d_properties(points[:, 2])

        ax.set_title(
            f"PID Robot | Time: {time[frame]:.2f} s | "
            f"Angle: {results['angle'][frame]:.2f}°"
        )

        return lines

    animation = FuncAnimation(
        fig,
        update,
        frames=len(time),
        interval=1000 * (time[1] - time[0]),
        blit=False
    )

    # Save as a 10-second MP4 at 30 FPS
    frame_step = max(1, round(1 / (30 * (time[1] - time[0]))))
    frame_indices = range(0, len(time), frame_step)

    video = FuncAnimation(
        fig,
        update,
        frames=frame_indices,
        interval=1000 / 30,
        blit=False
        
    )

    writer = FFMpegWriter(fps=30, bitrate=2500)
    video.save("robot_pid_animation.mp4", writer=writer)

    print("Video saved: robot_pid_animation.mp4")

    plt.show()

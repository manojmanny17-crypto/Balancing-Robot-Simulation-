import numpy as np


def calculate_acceleration(
    angle, torque, mass, length, gravity, inertia
):

    acceleration = (
        mass * gravity * length * np.sin(angle)
        + torque
    ) / inertia

    return acceleration


def update_state(angle, velocity, acceleration, dt):

    new_velocity = velocity + acceleration * dt

    new_angle = angle + new_velocity * dt

    return new_angle, new_velocity 
from config import MASS, LENGTH , GRAVITY 
from dynamics import calculate_acceleration, update_state

class Robot:

    def __init__(self):

        self.mass = MASS
        self.length = LENGTH
        self.gravity = GRAVITY

        self.inertia = self.mass * self.length**2

        self.angle = 0.0
        self.angular_velocity = 0.0

    def update(self,torque,dt):

        acceleration = calculate_acceleration(
            self.angle,
            torque,
            self.mass,
            self.length,
            self.gravity,
            self.inertia
        )

        self.angle, self.angular_velocity = update_state(
            self.angle,
            self.angular_velocity,
            acceleration,
            dt
    
        )


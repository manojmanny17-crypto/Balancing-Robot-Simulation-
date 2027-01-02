
import numpy as np
from scipy.linalg import solve_continuous_are


class LQR:

    def __init__(self, A, B, Q, R):

        self.A = A
        self.B = B
        self.Q = Q
        self.R = R

        # STEP 1: Calculate P using Riccati equation
        self.P = solve_continuous_are(
            self.A,
            self.B,
            self.Q,
            self.R
        )

        # STEP 2: Calculate feedback gain K
        self.K = np.linalg.solve(
            self.R,
            self.B.T @ self.P
        )

    def update(self, angle, angular_velocity):

        # STEP 3: Create state vector
        x = np.array([
            [angle],
            [angular_velocity]
        ])

        # STEP 4: Calculate control torque
        torque = -self.K @ x

        return torque.item()

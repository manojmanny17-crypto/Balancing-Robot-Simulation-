import numpy as np

# Simulation
DT = 0.01
SIMULATION_TIME = 10.0

# Robot
MASS = 1.0
LENGTH = 0.5
GRAVITY = 9.81

# PID gains
KP = 20.0
KI = 1.0
KD = 4.0

# Disturbance
DISTURBANCE_TIME = 5.0
DISTURBANCE_ANGLE = np.radians(20)

# Controller
TARGET_ANGLE = 0.0
MAX_TORQUE = 8.0

# Settling band
SETTLING_BAND = 0.5  
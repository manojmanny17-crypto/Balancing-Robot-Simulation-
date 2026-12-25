import numpy as np 

def print_state_history(results):

    time = results["time"]
    angle = results["angle"]
    velocity = results["velocity"]
    torque = results["torque"]

    print("\n-----STATE HISTORY-----")
    print("Time(s) | Angle(rad) | velocity(rad/s) | Torque(Nm)")

    # Print one sample every 0.5 seconds
    sample_times = np.arange(0,10,0.5)

    for sample_times in sample_times:

        index = np.argmin(np.abs(time - sample_times))

        print(
            f"{time[index]:6.2f} | "
            f"{np.radians(angle[index]):10.4f} | "
            f"{velocity[index]:15.4f} | "
            f"{torque[index]:10.4f}"
        )



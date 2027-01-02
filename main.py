# from simulation import run_simulation
# from plotting import plot_results
# from metrics import calculate_metrics
# from animation import animate_robot
# from state_space import print_state_history



# def main():

#     results = run_simulation()

#     metrics = calculate_metrics(results)

#     print("\n========== PID SIMULATION RESULTS ==========")

#     if metrics["settling_time"] is not None:

#         print(
#             f"Settling Time: "
#             f"{metrics['settling_time']:.3f} seconds"
#         )

#     else:
#         print("Settling Time: Not achieved")

#     print(f"Peak Angle: {metrics['peak_angle']:.3f} degrees")

#     print(f"Peak Torque: {metrics['peak_torque']:.3f} Nm")

#     print("============================================")

#     plot_results(results, metrics)
#     animate_robot(results, metrics)
#     print_state_history(results)


# if __name__ == "__main__":
#     main()


import matplotlib.pyplot as plt

from simulation import run_simulation
from metrics import calculate_metrics
from plotting import plot_results
from animation import animate_comparison 


def print_results(controller_name, metrics):

    print(f"\n========== {controller_name} RESULTS ==========")

    if metrics["settling_time"] is not None:
        print(f"Settling Time: {metrics['settling_time']:.3f} s")
    else:
        print("Settling Time: Not achieved")

    print(f"Peak Angle: {metrics['peak_angle']:.3f} degrees")
    print(f"Peak Torque: {metrics['peak_torque']:.3f} Nm")
    print(f"IAE: {metrics['iae']:.3f} degree-seconds")
    print(f"ISE: {metrics['ise']:.3f} degree²-seconds")
    print(f"Control Effort: {metrics['control_effort']:.3f} Nm²-seconds")

    print("=" * 45)


def main():

    # Run both simulations
    pid_results = run_simulation("PID")
    lqr_results = run_simulation("LQR")

    # Calculate metrics
    pid_metrics = calculate_metrics(pid_results)
    lqr_metrics = calculate_metrics(lqr_results)

    # Print performance results
    print_results("PID", pid_metrics)
    print_results("LQR", lqr_metrics)

    # Figure 1: PID
    plot_results(pid_results, pid_metrics, controller_name="PID")

    # Figure 2: LQR
    plot_results(lqr_results, lqr_metrics, controller_name="LQR")

    # Display both figures
    plt.show()

    # Animate both controllers
    animate_comparison(
        pid_results,
        pid_metrics,
        lqr_results,
        lqr_metrics
    )


if __name__ == "__main__":
    main()

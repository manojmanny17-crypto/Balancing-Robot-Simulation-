from simulation import run_simulation
from plotting import plot_results
from metrics import calculate_metrics
from animation import animate_robot
from state_space import print_state_history



def main():

    results = run_simulation()

    metrics = calculate_metrics(results)

    print("\n========== PID SIMULATION RESULTS ==========")

    if metrics["settling_time"] is not None:

        print(
            f"Settling Time: "
            f"{metrics['settling_time']:.3f} seconds"
        )

    else:
        print("Settling Time: Not achieved")

    print(f"Peak Angle: {metrics['peak_angle']:.3f} degrees")

    print(f"Peak Torque: {metrics['peak_torque']:.3f} Nm")

    print("============================================")

    plot_results(results, metrics)
    animate_robot(results, metrics)
    print_state_history(results)


if __name__ == "__main__":
    main()

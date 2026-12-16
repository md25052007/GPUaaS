"""

I made this file to test the experiments given in the task document.

"""

from typing import Any

import matplotlib.pyplot as plt
import numpy as np
from numpy.typing import NDArray

from gpu_scheduler.simulation.generator import generate_jobs
from gpu_scheduler.simulation.simulate import simulate_jobs
from task1.job_dataclass import Job


def compare_both_on_seed(seed: int, arrival_max: int, print_results: bool = True) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, float]]:

    # I am generating 20 jobs with a particular seed for both algorithms.
    
    jobs_list: list[Job] = generate_jobs(20, seed, arrival_max, 2, 10, 0, 20)

    result_fifo = simulate_jobs(jobs_list, "FIFO")

    result_edf = simulate_jobs(jobs_list, "EDF")

    mean_fifo_lateness: float = 0.0

    mean_edf_lateness: float = 0.0

    maximum_fifo_lateness: float = result_fifo[0]["lateness"]
    
    maximum_edf_lateness: float = result_edf[0]["lateness"]

    total_fifo_tardiness: int = 0

    total_edf_tardiness: int = 0

    num_fifo_late_jobs: int = 0

    num_edf_late_jobs: int = 0

    for i in range(len(result_fifo)):

        mean_fifo_lateness += result_fifo[i]["lateness"]

        mean_edf_lateness += result_edf[i]["lateness"]

        maximum_fifo_lateness = max(maximum_fifo_lateness, result_fifo[i]["lateness"])

        maximum_edf_lateness = max(maximum_edf_lateness, result_edf[i]["lateness"])

        total_fifo_tardiness += result_fifo[i]["tardiness"]

        total_edf_tardiness += result_edf[i]["tardiness"]

        if (result_fifo[i]["lateness"] > 0):

            num_fifo_late_jobs += 1

        if (result_edf[i]["lateness"] > 0):

            num_edf_late_jobs += 1

    mean_fifo_lateness /= len(result_fifo)

    mean_edf_lateness /= len(result_edf)

    if (print_results):

        print("Results:")

        print("For fifo:")

        print(f"Mean lateness: {mean_fifo_lateness}")

        print(f"Maximum lateness: {maximum_fifo_lateness}")

        print(f"Total tardiness: {total_fifo_tardiness}")

        print(f"Number of late jobs {num_fifo_late_jobs}")

        print("\n")

        print("For edf:")
        
        print(f"Mean lateness: {mean_edf_lateness}")
        
        print(f"Maximum lateness: {maximum_edf_lateness}")
        
        print(f"Total tardiness: {total_edf_tardiness}")
        
        print(f"Number of late jobs {num_edf_late_jobs}")

    metrics: dict[str, float] = {
        "mean_fifo_lateness": mean_fifo_lateness,
        "mean_edf_lateness": mean_edf_lateness,
        "maximum_fifo_lateness": maximum_fifo_lateness,
        "maximum_edf_lateness": maximum_edf_lateness,
        "total_fifo_tardiness": total_fifo_tardiness,
        "total_edf_tardiness": total_edf_tardiness,
        "num_fifo_late_jobs": num_fifo_late_jobs,
        "num_edf_late_jobs": num_edf_late_jobs
    }

    return result_fifo, result_edf, metrics


    
if __name__ == "__main__":

    # This is to draw the plots for the seed 42.

    result_fifo, result_edf, _ = compare_both_on_seed(42, 60)

    x: NDArray[np.int64] = np.arange(20)

    fifo_lateness = [result["lateness"] for result in result_fifo]

    edf_lateness = [result["lateness"] for result in result_edf]

    width = 0.35

    plt.bar(x - width/2, fifo_lateness, width, label="FIFO")

    plt.bar(x + width/2, edf_lateness, width, label="EDF")

    plt.xlabel("Job ID")

    plt.ylabel("Lateness")

    plt.title("FIFO vs EDF: Lateness per Job")

    plt.xticks(x, [f"J{i+1}" for i in range(20)])

    plt.axhline(y=0, linewidth=0.8)

    plt.legend()

    plt.tight_layout()

    plt.show()

    # Now we are going to loop over seeds from 0 to 99. Arrival time is from 0 to 60.

    avg_fifo_mean_lateness_60: float = 0.0

    avg_edf_mean_lateness_60: float = 0.0

    avg_fifo_maximum_lateness_60: float = 0.0

    avg_edf_maximum_lateness_60: float = 0.0

    avg_fifo_total_tardiness_60: float = 0.0

    avg_edf_total_tardiness_60: float = 0.0

    avg_fifo_num_late_jobs_60: float = 0.0

    avg_edf_num_late_jobs_60: float = 0.0

    for seed in range(100):

        _1, _2, metrics = compare_both_on_seed(seed, 60, False)

        avg_fifo_mean_lateness_60 += metrics["mean_fifo_lateness"]

        avg_edf_mean_lateness_60 += metrics["mean_edf_lateness"]

        avg_fifo_maximum_lateness_60 += metrics["maximum_fifo_lateness"]

        avg_edf_maximum_lateness_60 += metrics["maximum_edf_lateness"]

        avg_fifo_total_tardiness_60 += metrics["total_fifo_tardiness"]

        avg_edf_total_tardiness_60 += metrics["total_edf_tardiness"]

        avg_fifo_num_late_jobs_60 += metrics["num_fifo_late_jobs"]

        avg_edf_num_late_jobs_60 += metrics["num_edf_late_jobs"]

    # Now we are going to loop over seeds from 0 to 99. Arrival time is from 0 to 200.

    avg_fifo_mean_lateness_200: float = 0.0

    avg_edf_mean_lateness_200: float = 0.0

    avg_fifo_maximum_lateness_200: float = 0.0

    avg_edf_maximum_lateness_200: float = 0.0

    avg_fifo_total_tardiness_200: float = 0.0

    avg_edf_total_tardiness_200: float = 0.0

    avg_fifo_num_late_jobs_200: float = 0.0

    avg_edf_num_late_jobs_200: float = 0.0

    for seed in range(100):

        _1, _2, metrics = compare_both_on_seed(seed, 200, False)

        avg_fifo_mean_lateness_200 += metrics["mean_fifo_lateness"]

        avg_edf_mean_lateness_200 += metrics["mean_edf_lateness"]

        avg_fifo_maximum_lateness_200 += metrics["maximum_fifo_lateness"]

        avg_edf_maximum_lateness_200 += metrics["maximum_edf_lateness"]

        avg_fifo_total_tardiness_200 += metrics["total_fifo_tardiness"]

        avg_edf_total_tardiness_200 += metrics["total_edf_tardiness"]

        avg_fifo_num_late_jobs_200 += metrics["num_fifo_late_jobs"]

        avg_edf_num_late_jobs_200 += metrics["num_edf_late_jobs"]

        # Calculate averages over 100 seeds.

    avg_fifo_mean_lateness_60 /= 100
    avg_edf_mean_lateness_60 /= 100

    avg_fifo_maximum_lateness_60 /= 100
    avg_edf_maximum_lateness_60 /= 100

    avg_fifo_total_tardiness_60 /= 100
    avg_edf_total_tardiness_60 /= 100

    avg_fifo_num_late_jobs_60 /= 100
    avg_edf_num_late_jobs_60 /= 100

    avg_fifo_mean_lateness_200 /= 100
    avg_edf_mean_lateness_200 /= 100

    avg_fifo_maximum_lateness_200 /= 100
    avg_edf_maximum_lateness_200 /= 100

    avg_fifo_total_tardiness_200 /= 100
    avg_edf_total_tardiness_200 /= 100

    avg_fifo_num_late_jobs_200 /= 100
    avg_edf_num_late_jobs_200 /= 100

    print("\n\nResults for arrival time 0 to 60:")

    print("\nFor FIFO:")

    print(f"Average mean lateness: {avg_fifo_mean_lateness_60}")
    print(f"Average maximum lateness: {avg_fifo_maximum_lateness_60}")
    print(f"Average total tardiness: {avg_fifo_total_tardiness_60}")
    print(f"Average number of late jobs: {avg_fifo_num_late_jobs_60}")

    print("\nFor EDF:")

    print(f"Average mean lateness: {avg_edf_mean_lateness_60}")
    print(f"Average maximum lateness: {avg_edf_maximum_lateness_60}")
    print(f"Average total tardiness: {avg_edf_total_tardiness_60}")
    print(f"Average number of late jobs: {avg_edf_num_late_jobs_60}")


    print("\n\nResults for arrival time 0 to 200:")

    print("\nFor FIFO:")

    print(f"Average mean lateness: {avg_fifo_mean_lateness_200}")
    print(f"Average maximum lateness: {avg_fifo_maximum_lateness_200}")
    print(f"Average total tardiness: {avg_fifo_total_tardiness_200}")
    print(f"Average number of late jobs: {avg_fifo_num_late_jobs_200}")

    print("\nFor EDF:")

    print(f"Average mean lateness: {avg_edf_mean_lateness_200}")
    print(f"Average maximum lateness: {avg_edf_maximum_lateness_200}")
    print(f"Average total tardiness: {avg_edf_total_tardiness_200}")
    print(f"Average number of late jobs: {avg_edf_num_late_jobs_200}")
        



from typing import Any

from task1.job_dataclass import Job

"""

This is a file I made for practice and isn't a particular task in the file. In the simulate.py file, I just
combined the logic I wrote for both. This is based on the study material for week 1.


"""


def fifo(jobs: list[Job]) -> list[dict[str, Any]]:

    """
    
    Executes a list of Jobs with fifo rule.

    Args:

        jobs (list[dict[str, Any]]): The list of jobs to execute.

    Returns:
        The list of results.

    
    """

    jobs = sorted(jobs, key=lambda job: job.arrival)

    current_time: int = 0

    results: list[dict[str, Any]] = []

    for job in jobs:
        start: int = max(current_time, job.arrival)
        completion: int = start + job.duration

        waiting: int = start - job.arrival
        turnaround: int = completion - job.arrival

        results.append(
            {
                "id": job.job_id,
                "start": start,
                "completion": completion,
                "waiting": waiting,
                "turnaround": turnaround,
                "deadline": job.deadline,
                "lateness": completion - job.deadline,
                "tardiness": max(0, completion - job.deadline)
            }
        )

        current_time = completion

    return results


def calculate_metrics(results: list[dict[str, Any]]) -> dict[str, Any]:

    if not results:
        return {
            "average_wait_time": 0.0,
            "average_turnaround_time": 0.0,
            "gpu_usage_percentage": 0,
        }

    num_jobs: int = len(results)

    avg_waiting: float = 0.0

    avg_turnaround_time: float = 0.0

    total_run_time: int = 0

    total_time: int = 0

    first_arrival: int = results[0]["start"] - results[0]["waiting"]

    last_completion: int = 0

    for result in results:
        avg_waiting += result["waiting"]

        avg_turnaround_time += result["turnaround"]

        total_run_time += result["completion"] - result["start"]

        first_arrival = min(first_arrival, result["start"] - result["waiting"])

        last_completion = max(last_completion, result["completion"])

    total_time = last_completion - first_arrival

    gpu_usage_percentage: float = (
        (total_run_time / total_time) * 100 if (total_time != 0) else 0.0
    )

    avg_waiting /= num_jobs

    avg_turnaround_time /= num_jobs

    gpu_metrics: dict[str, Any] = {
        "average_waiting_time": avg_waiting,
        "average_turnaround_time": avg_turnaround_time,
        "gpu_usage_percentage": gpu_usage_percentage,
    }

    return gpu_metrics

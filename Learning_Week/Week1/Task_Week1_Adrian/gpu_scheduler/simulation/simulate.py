import heapq
from typing import Any

from task1.job_dataclass import Job


def simulate_jobs(job_list: list[Job], policy: str) -> list[dict[str, Any]]:

    if policy not in ("FIFO", "EDF"):
        raise ValueError("Policy must be either FIFO or EDF")

    if not job_list:
        return []

    jobs = sorted(job_list, key=lambda job: job.arrival)

    current_time: int = 0
    job_idx: int = 0

    ready_queue: list[tuple[int, int, str, Job]] = []

    results: list[dict[str, Any]] = []

    while job_idx < len(jobs) or ready_queue:

        while job_idx < len(jobs) and jobs[job_idx].arrival <= current_time:

            job = jobs[job_idx]

            if policy == "FIFO":
                priority = job.arrival
            else:
                priority = job.deadline

            heapq.heappush(
                ready_queue,
                (priority, job.arrival, job.job_id, job)
            )

            job_idx += 1

        if not ready_queue:
            current_time = jobs[job_idx].arrival
            continue

        _, _, _, job = heapq.heappop(ready_queue)

        start_time = current_time
        completion_time = start_time + job.duration

        lateness = completion_time - job.deadline
        tardiness = max(0, lateness)

        results.append(
            {
                "id": job.job_id,
                "arrival": job.arrival,
                "start": start_time,
                "completion": completion_time,
                "deadline": job.deadline,
                "waiting": start_time - job.arrival,
                "turnaround": completion_time - job.arrival,
                "lateness": lateness,
                "tardiness": tardiness,
            }
        )

        current_time = completion_time

    return results
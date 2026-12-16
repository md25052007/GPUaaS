import heapq
from typing import Any

from task1.job_dataclass import Job

"""

This is a file I made for practice and isn't a particular task in the file. In the simulate.py file, I just
combined the logic I wrote for both. For the edf function I am using heaps to make the complexity O(n logn)
instead of O(n^2).


"""


def edf(jobs: list[Job]) -> list[dict[str, Any]]:

    # I am using heaps here to make the implemenation O(n logn)

    if len(jobs) == 0:
        return []

    jobs = sorted(jobs, key=lambda job: job.arrival)

    curr_time: int = jobs[0].arrival

    arrived_jobs: list[tuple[int, int, str, Job]] = []

    curr_job_idx: int = 0

    while curr_job_idx < len(jobs):
        job = jobs[curr_job_idx]

        if job.arrival > curr_time:
            break

        heapq.heappush(arrived_jobs, (job.deadline, job.arrival, job.job_id, job))

        curr_job_idx += 1

    results: list[dict[str, Any]] = []

    while arrived_jobs or (curr_job_idx < len(jobs)):
        _, _, _, job = heapq.heappop(arrived_jobs)

        start: int = max(curr_time, job.arrival)

        waiting_time = start - job.arrival

        completion_time = job.duration + start

        turnaround_time = completion_time - job.arrival

        results.append(
            {
                "id": job.job_id,
                "start": start,
                "completion": completion_time,
                "waiting": waiting_time,
                "turnaround": turnaround_time,
                "deadline": job.deadline,
                "completed_before_deadline": completion_time <= job.deadline,
            }
        )

        curr_time = completion_time

        while curr_job_idx < len(jobs):
            job = jobs[curr_job_idx]

            if len(arrived_jobs) == 0:
                curr_time = max(curr_time, job.arrival)

            if job.arrival > curr_time:
                break

            heapq.heappush(arrived_jobs, (job.deadline, job.arrival, job.job_id, job))

            curr_job_idx += 1

    return results



import numpy as np
from numpy.typing import NDArray

from task1.job_dataclass import Job


def generate_jobs(num_jobs: int, seed: int, arrival_max: int, duration_min: int, duration_max: int, slack_min: int, slack_max: int) -> list[Job]:

    """
    
    I know the task gave a certain constraint for the arrival time and so on, but I wrote a general function.

    Later I call this function based on the given constraint.


    """

    rng = np.random.default_rng(seed)

    arrival_times: NDArray[np.int64] = rng.integers(0, arrival_max + 1, size=num_jobs)

    job_ids: list[str] = []

    for i in range(num_jobs):

        job_ids.append(f"J{i + 1}")

    durations: NDArray[np.int64] = rng.integers(duration_min, duration_max + 1, size=num_jobs)

    slacks: NDArray[np.int64] = rng.integers(slack_min, slack_max + 1, size=num_jobs)

    deadlines = arrival_times + durations + slacks

    job_list: list[Job] = []

    for i in range(num_jobs):

        job_list.append(Job(job_ids[i], arrival_times[i], durations[i], deadlines[i]))

    return job_list


if __name__ == "__main__":

    # This is to test the generator. I have set the seed to be 42, as given in the task.

    job_list = generate_jobs(20, 42, 20, 2, 10, 0, 20)

    print(job_list)

    
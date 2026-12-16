"""

The task asked us to test the simulation function with three test jobs. The task does not mention arrival times, I have assumed that they all
arrive at 0.


"""

from gpu_scheduler.simulation.simulate import simulate_jobs
from task1.job_dataclass import Job


def test_3_job_simulation() -> None:

    job_list: list[Job] = [Job("A", 0, 4, 10), Job("B", 0, 2, 3), Job("C", 0, 3, 6)]

    result_fifo = simulate_jobs(job_list, "FIFO")

    result_edf = simulate_jobs(job_list, "EDF")

    total_fifo_tardiness: int = 0

    maximum_fifo_lateness: int = result_fifo[0]["lateness"]

    total_edf_tardiness: int = 0
    
    maximum_edf_lateness: int = result_edf[0]["lateness"]

    for i in range(3):

        total_fifo_tardiness += result_fifo[i]["tardiness"]

        total_edf_tardiness += result_edf[i]["tardiness"]

        maximum_fifo_lateness = max(maximum_fifo_lateness, result_fifo[i]["lateness"])

        maximum_edf_lateness = max(maximum_edf_lateness, result_edf[i]["lateness"])

    assert total_fifo_tardiness == 6

    assert maximum_fifo_lateness == 3

    assert total_edf_tardiness == 0

    assert maximum_edf_lateness == -1


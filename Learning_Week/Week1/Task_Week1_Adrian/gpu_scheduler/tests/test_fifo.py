from gpu_scheduler.scheduler.fifo import calculate_metrics, fifo
from task1.job_dataclass import Job

jobs = [
    {"id": "J1", "arrival": 5, "burst": 4},
    {"id": "J2", "arrival": 10, "burst": 2},
    {"id": "J3", "arrival": 10, "burst": 4},
]

jobs_class_form: list[Job] = [Job.from_dict(job) for job in jobs]


def test_fifo() -> None:

    results = fifo(jobs_class_form)

    actual_result = [
        {"id": "J1", "start": 5, "completion": 9, "waiting": 0, "turnaround": 4},
        {"id": "J2", "start": 10, "completion": 12, "waiting": 0, "turnaround": 2},
        {"id": "J3", "start": 12, "completion": 16, "waiting": 2, "turnaround": 6},
    ]

    assert actual_result == results


def test_calculate_metrics() -> None:

    results = fifo(jobs_class_form)

    metrics = calculate_metrics(results)

    actual_metrics = {
        "average_waiting_time": 2 / 3,
        "average_turnaround_time": 4.0,
        "gpu_usage_percentage": (10 / 11) * 100,
    }

    assert actual_metrics == metrics


def test_fifo_empty_jobs():

    assert fifo([]) == []


def test_fifo_single_job() -> None:

    jobs = [{"id": "J1", "arrival": 5, "burst": 2}]

    jobs_single_element_class_form: list[Job] = [Job.from_dict(jobs[0])]

    result = fifo(jobs_single_element_class_form)

    assert result == [
        {"id": "J1", "start": 5, "completion": 7, "waiting": 0, "turnaround": 2}
    ]


def test_fifo_same_arrival() -> None:

    jobs = [
        {"id": "J1", "arrival": 5, "burst": 2},
        {"id": "J2", "arrival": 5, "burst": 7},
        {"id": "J3", "arrival": 5, "burst": 4},
    ]

    jobs_same_arrival_class_form: list[Job] = [Job.from_dict(job) for job in jobs]

    results = fifo(jobs_same_arrival_class_form)

    assert results == [
        {"id": "J1", "start": 5, "completion": 7, "waiting": 0, "turnaround": 2},
        {"id": "J2", "start": 7, "completion": 14, "waiting": 2, "turnaround": 9},
        {"id": "J3", "start": 14, "completion": 18, "waiting": 9, "turnaround": 13},
    ]

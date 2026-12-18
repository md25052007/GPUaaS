from .Job import Job
from .Simulator import simulate

test_jobs = [
    Job(1, 0, 4, 10),
    Job(2, 0, 2, 3),
    Job(3, 0, 3, 6)
]

for algorithm in ["FIFO", "EDF"]:

    results = simulate(test_jobs, algorithm)

    total_tardiness = sum(
        job["Tardiness"] for job in results
    )

    max_lateness = max(
        job["Lateness"] for job in results
    )

    print("\n", algorithm)
    print("Execution order:", [j["Job"] for j in results])
    print("Total tardiness:", total_tardiness)
    print("Maximum lateness:", max_lateness)

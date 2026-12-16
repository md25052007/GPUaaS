FIFO vs EDF Scheduling Simulation :-

This project simulates and compares FIFO and EDF non-preemptive scheduling on a single GPU across 20 randomly generated jobs, verified on a 3-job manual test case and evaluated across 100 random seeds and multiple arrival-time distributions.

PREFERRED ALGORITHM-
EDF performed better overall. (especially in 0-60 congested arrival range)
Across 100 seeds, EDF achieved substantially lower Maximum lateness and lower Total tardiness than FIFO.
reason:-EDF always prioritizes the most urgent available deadline, it prevents urgent jobs from sitting behind jobs with generous slack, dramatically reducing worst-case deadline misses.


ON PARTICULAR SEED OR METRIC:-
FIFO can outperform EDF in terms of men lateness or occasionally total tardiness
reason:-
1.Mean Lateness depends on completion time, not deadlines.If an urgent job has a long duration, EDF runs it ahead of shorter jobs, pushing back every subsequent completion time and increasing mean lateness. i.e,
When the GPU is overloaded, EDF may devote time to a long job with an imminent deadline that is already close to (or past) being late, causing several subsequent shorter jobs to miss their deadlines too, whereas FIFO might finish an earlier, shorter job on time

2.Non-preemptive release-time blocking: Because jobs arrive over time and cannot be interrupted once started, EDF is no longer mathematically guaranteed to minimize maximum lateness on every single instance (unlike the case where all jobs arrive at time 0)


EFFECT OF ARRIVAL TIME RANGE ON PERFORMANCE:-
Increasing the arrival-time range significantly improved performance for both algorithms and narrowed the gap between FIFO and EDF

At 0-60 (Heavy Congestion): Roughly 120 units of work arrive in just 60 time units, creating long queues, heavy tardiness, and frequent deadline conflicts where EDF's deadline awareness makes a large difference

At 0-120 (Moderate Load): Arrivals roughly match GPU capacity, shrinking queue lengths and cutting lateness and tardiness sharply.

At 0-200 (Light Load / Sparse Arrivals): Work is spread across 200 time units (roughly 60% GPU utilization). The GPU is often idle between jobs, and when a job arrives, the ready queue typically contains only 0 or 1 waiting job. With little competition for the GPU, both algorithms produce negative mean lateness, near-zero tardiness, and nearly identical results.



Deliverables Included
- edf_fifo.py: Full Python implementation of job generation, common non-preemptive FIFO/EDF simulator, 3-job verification, Seed 42 analysis, 100-seed experiments, and arrival-range experiments.
- lateness_comparison_seed42.png: Per-job lateness comparison plot for Seed 42.
- arrival_range_comparison.png: 100-seed metric comparison across 0-60, 0-120, and 0-200 arrival ranges.

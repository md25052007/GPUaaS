# GPUaaS Job Scheduling: FIFO vs EDF

**Student Name:** Adrian  
**Roll Number:** 251ME303  
**Project:** GPU-as-a-Service (GPUaaS) Job Scheduling Simulation
**Task:** Task for Week 1

---

## 1. Project Overview

This project implements and evaluates two job scheduling algorithms for a GPU-as-a-Service (GPUaaS) environment:

1. **First-In, First-Out (FIFO)**
2. **Earliest Deadline First (EDF)**

The objective is to simulate how different scheduling strategies handle incoming GPU jobs and compare their performance using scheduling metrics.

The simulation considers job arrival times, execution times (burst times), and deadlines. Both algorithms operate under a non-preemptive scheduling policy.

The project also investigates how changing the distribution of job arrival times affects the performance of the scheduling algorithms.

## 2. Scheduling Algorithms

### FIFO (First-In, First-Out)

FIFO schedules jobs in the order in which they arrive.

- Jobs that have already arrived are eligible for execution.
- The earliest-arriving eligible job is selected.
- Once execution begins, a job runs until completion.
- If no jobs are available, the GPU remains idle until the next job arrives.

### EDF (Earliest Deadline First)

EDF schedules jobs according to their deadlines.

- Only jobs that have already arrived are eligible for execution.
- Among eligible jobs, the job with the earliest deadline is selected.
- Jobs are non-preemptive.
- If no jobs are available, the GPU remains idle until the next job arrives.

## 3. Task Details

The dataclass is in the task1 folder. The test run on 3 jobs is in the testing folder. All the other experiments are in the `experiments.py`, present in gpu_scheduler folder.

## 4. Implementation Details

### 4.1 Dataclass Task

Jobs are represented using a Python dataclass.

Each job contains the information required for scheduling and simulation:

- Job ID
- Arrival time
- Burst time (execution duration)
- Deadline

This dataclass is present in `gpu_scheduler/task1/job_dataclass.py`

### 4.2 Job Generation

A job generator is implemented in:

`gpu_scheduler/simulation/generator.py`

The generator creates random jobs using a specified seed.

This allows experiments to be reproduced and ensures that both scheduling algorithms are evaluated using identical sets of jobs.

### 4.3 Scheduling Simulation

A common simulator is implemented in:

`gpu_scheduler/simulation/simulate.py`

The simulator supports both FIFO and EDF.

It handles:

- Job arrivals.
- Selection of eligible jobs.
- GPU idle periods.
- Job execution and completion.
- Completion time calculation.
- Lateness calculation.
- Tardiness calculation.

The same simulator is used for both algorithms to ensure a consistent comparison.

### 4.4 Testing

Pytest is used to verify the correctness of the scheduling implementations.

The tests cover different scheduling scenarios, including:

- Normal scheduling.
- Jobs arriving at different times.
- Multiple jobs with different deadlines.
- GPU idle periods.
- Scheduling order.
- Completion and timing calculations.

## 5. Performance Metrics

The following metrics are used to evaluate the scheduling algorithms.

### 5.1 Completion Time

The time at which a job finishes execution.

### 5.2 Lateness

Lateness measures the difference between a job's completion time and its deadline.

A positive lateness indicates that the job missed its deadline. A negative value indicates that it completed before its deadline.

### 5.3 Tardiness

Tardiness measures the amount by which a job misses its deadline.


### 5.4 Mean Lateness

The arithmetic mean of lateness across all jobs.


### 5.5 Maximum Lateness

The maximum lateness observed among all jobs.



### 5.6 Total Tardiness

The sum of tardiness across all jobs.



### 5.7 Number of Late Jobs

The number of jobs whose lateness is strictly positive.



## 6. Experimental Evaluation

A separate experiment script is used to compare FIFO and EDF under different job arrival distributions.

### 6.1 Experimental Configuration

The experiments use the following configuration:

| Parameter | Value |
|---|---:|
| Number of jobs per experiment | 20 |
| Number of random seeds | 100 |
| Random seeds | 0–99 |
| Burst time range | 2–10 |
| First arrival time range | 0–60 |
| Second arrival time range | 0–200 |

Both scheduling algorithms receive the same generated jobs for each seed.

This ensures that the comparison is fair and that differences in results arise from the scheduling algorithms rather than differences in generated workloads.

### 6.2 Experiment 1: Arrival Times from 0 to 60

For each seed from 0 to 99:

1. Generate 20 random jobs.
2. Run the FIFO scheduling simulation.
3. Run the EDF scheduling simulation using the same jobs.
4. Calculate the performance metrics.
5. Accumulate the results.

After all 100 experiments, calculate the average of each metric.

### 6.3 Experiment 2: Arrival Times from 0 to 200

The same procedure is repeated, but the maximum possible arrival time is increased to 200.

This experiment investigates how a wider distribution of job arrival times affects scheduling performance.

### 6.4 Averaging Across Experiments

For each scheduling algorithm, the following quantities are averaged over the 100 random seeds:

- Mean lateness.
- Maximum lateness.
- Total tardiness.
- Number of late jobs.

This provides a more representative comparison than relying on a single random workload.

## 7. Visualization

Matplotlib is used to visualize the scheduling results.

A bar chart compares the lateness of individual jobs under FIFO and EDF.

The visualization uses:

- X-axis: Job ID.
- Y-axis: Lateness.
- Separate bars for FIFO and EDF.
- A horizontal reference line at zero lateness.

The visualization is generated using seed 42 and an arrival-time range of 0–60.


## 8. Continuous Integration

The project uses a CI configuration to automate code quality checks.

The development workflow includes:

- Running tests using Pytest.
- Checking code quality using Ruff.
- Performing static type checking using Mypy.
- Using feature branches for development.
- Integrating changes into the main branch through pull requests.

## 9. Project Objectives

The main objectives of this project are:

1. Understand and implement GPU job scheduling algorithms.
2. Develop a common simulation framework for evaluating different scheduling policies.
3. Ensure that scheduling decisions consider only jobs that have already arrived.
4. Compare FIFO and EDF under non-preemptive scheduling.
5. Investigate the effect of job arrival distributions on scheduling performance.
6. Evaluate scheduling algorithms using lateness and tardiness metrics.
7. Develop reproducible experiments using random seeds.
8. Apply software engineering practices, including modular design, testing, type checking, and version control.

## 10. Results and Observations

### 10.1 Which algorithm performed better overall, and on which metrics?

EDF performed better overall than FIFO across both arrival-time distributions.

For arrival times between 0 and 60, the average results across 100 seeds were:

| Metric | FIFO | EDF | Better |
|---|---:|---:|---|
| Average mean lateness | 20.0405 | 18.3125 | EDF |
| Average maximum lateness | 54.26 | 48.22 | EDF |
| Average total tardiness | 432.71 | 392.49 | EDF |
| Average number of late jobs | 15.54 | 15.71 | FIFO |

EDF achieved lower average mean lateness, lower maximum lateness, and lower total tardiness. However, FIFO had a slightly lower average number of late jobs.

For arrival times between 0 and 200, the average results were:

| Metric | FIFO | EDF | Better |
|---|---:|---:|---|
| Average mean lateness | -5.7725 | -5.97 | EDF |
| Average maximum lateness | 9.13 | 6.05 | EDF |
| Average total tardiness | 26.02 | 18.93 | EDF |
| Average number of late jobs | 4.00 | 3.57 | EDF |

EDF performed better across all four metrics in this experiment.

Therefore, EDF demonstrated better overall scheduling performance, particularly in reducing maximum lateness and total tardiness.

### 10.2 Did the other algorithm perform better on any particular seed or metric? Why?

Yes. FIFO performed better on the average number of late jobs in the 0–60 arrival-time experiment.

FIFO averaged 15.54 late jobs, compared to 15.71 for EDF.

Additionally, in the individual experiment using seed 42 with arrival times between 0 and 60, the results were:

| Metric | FIFO | EDF |
|---|---:|---:|
| Mean lateness | 25.7 | 22.7 |
| Maximum lateness | 61 | 51 |
| Total tardiness | 527 | 460 |
| Number of late jobs | 18 | 18 |

EDF performed better on the first three metrics, while both algorithms produced the same number of late jobs.

The reason FIFO can occasionally outperform EDF on a particular metric is that the two algorithms prioritize jobs differently.

FIFO prioritizes arrival order, whereas EDF prioritizes deadlines. A job with an earlier deadline may require more execution time, potentially delaying several other jobs. Conversely, FIFO may sometimes execute a sequence of jobs that happens to produce a better result for a particular metric.

Thus, EDF does not necessarily outperform FIFO on every individual workload or every metric.

### 10.3 How did increasing the arrival-time range from 0–60 to 0–200 affect scheduling performance?

Increasing the arrival-time range from 0–60 to 0–200 significantly improved the observed scheduling metrics for both algorithms.

The comparison is shown below:

| Metric | FIFO (0–60) | FIFO (0–200) | EDF (0–60) | EDF (0–200) |
|---|---:|---:|---:|---:|
| Average mean lateness | 20.0405 | -5.7725 | 18.3125 | -5.97 |
| Average maximum lateness | 54.26 | 9.13 | 48.22 | 6.05 |
| Average total tardiness | 432.71 | 26.02 | 392.49 | 18.93 |
| Average number of late jobs | 15.54 | 4.00 | 15.71 | 3.57 |

The wider arrival-time distribution resulted in fewer jobs competing for execution at the same time. This reduced scheduling contention and allowed the GPU to process jobs with fewer deadline violations.

Both algorithms experienced substantial reductions in maximum lateness, total tardiness, and the number of late jobs.

The average mean lateness also became negative for both algorithms, indicating that, on average, jobs completed before their deadlines.

EDF continued to outperform FIFO across all four metrics in the 0–200 experiment.

**Overall observation:** Increasing the arrival-time range improved the performance of both scheduling algorithms because jobs were more spread out over time, reducing competition for GPU execution. EDF consistently achieved lower maximum lateness and total tardiness, demonstrating its effectiveness in deadline-oriented scheduling.

---

**Student:** Adrian  
**Roll Number:** 251ME303
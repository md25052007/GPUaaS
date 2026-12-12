# GPU-as-a-Service Scheduling

Smarter GPU clouds, cheaper AI training. An IET NITK Project Expo 2026–27 project.

## The problem

Renting GPUs from the cloud is expensive: GPU machines cost 5–8x more per hour than CPU-only ones. Training jobs keep arriving, each with a deadline, so a scheduler has to keep deciding three things at once:

- which GPU machines to rent
- which jobs run now and which wait
- how each machine's GPUs are split between jobs

It has to do this without knowing which jobs will arrive next. Rent too much and money is wasted. Rent too little and jobs finish late, which also costs money.

## Our approach

**1. Reproduce.** We rebuild the scheduler from Filippini et al. (IEEE TSC, 2023) in Python. It builds many randomized greedy plans, keeps the best ones, and improves the best plan with path relinking. In the paper it cut cost by 23–97% on average compared with simple rules like Earliest Deadline First. Runtimes are measured on free Colab/Kaggle GPUs and fed into a cloud simulator.

**2. Extend.** In the paper, every GPU belongs to exactly one job. We let jobs share a GPU:

- **MPS-style sharing:** several jobs run on one GPU at once. We measure the real slowdown on free GPUs.
- **MIG-style sharing:** the GPU is split into fixed slices. This part is simulated, since free GPUs don't support MIG.

The scheduler then decides when sharing a GPU is worth the slowdown.

## Plan (12 weeks)

| Weeks | Phase | Goal |
|---|---|---|
| 1–4 | Learning | Python, Git, pytest, scheduling basics, optimization, PyTorch and GPU timing, simulation |
| 5–6 | Build the world | Simulator, baseline schedulers, runtime predictor |
| 7–8 | Reproduce the paper | Path-relinking scheduler that beats the baselines |
| 9–10 | Go beyond | GPU sharing: slowdown model, MPS-style and MIG-style scheduling |
| 11–12 | Showcase | Benchmarks, report, expo demo |

The week 8 milestone doesn't move. If time runs short, MIG-style sharing is cut first.

## Checklist

### Weeks 1–4: Learning
- [x] Accounts set up (GitHub, Colab, Kaggle with phone verification)
- [x] Week 1: Python, NumPy/pandas and Git basics
- [x] Week 1: pytest basics
- [x] Week 1: scheduling basics (FIFO, EDF, Priority, tardiness)
- [x] Week 1: FIFO vs EDF vs Priority simulator, with tests
- [ ] Week 2: bin packing solved exactly, greedily, and with GRASP + path relinking
- [ ] Week 3: mini GPU profiler and runtime regression model
- [ ] Week 3: test whether NVIDIA MPS runs on Colab/Kaggle
- [ ] Week 4: design doc, repo skeleton, learning demo

### Weeks 5–6: Build the world
- [ ] Job trace generator (arrivals, due dates, weights)
- [ ] Event-driven simulator with cost accounting
- [ ] FIFO, EDF and Priority baselines
- [ ] GPU profiling runs and VM catalog
- [ ] Runtime prediction model with reported error

### Weeks 7–8: Reproduce the paper
- [ ] Pressure-based greedy and randomized greedy
- [ ] Path relinking with two-step lookahead
- [ ] Post-processing for idle GPUs
- [ ] Exact-solver check on small cases (PuLP)
- [ ] DP baseline
- [ ] **Milestone:** path relinking beats EDF and greedy on cost

### Weeks 9–10: GPU sharing
- [ ] Co-run profiling: solo vs shared runtimes
- [ ] Slowdown prediction model
- [ ] MPS-style shared slots in the scheduler
- [ ] MIG-style simulated slices
- [ ] Sharing-aware path relinking

### Weeks 11–12: Showcase
- [ ] Cost and scalability experiments
- [ ] Exclusive vs MIG-style vs MPS-style comparison
- [ ] Plots and result tables
- [ ] Final report and README
- [ ] Expo demo and poster

## Tech stack

Python · NumPy · pandas · PyTorch · scikit-learn · PuLP · Google Colab · Kaggle · Git

## Team

**Mentors:** Sanskruti Sandeep Hiwase, D Maithreya

**Mentees:** Adrian Vincent Carvalho, C Sree Chaitra, Sankalp Saxena, Yashas S

## Reference

F. Filippini, M. Lattuada, M. Ciavotta, A. Jahani, D. Ardagna and E. Amaldi, "A Path Relinking Method for the Joint Online Scheduling and Capacity Allocation of DL Training Workloads in GPU as a Service Systems," *IEEE Transactions on Services Computing*, vol. 16, no. 3, pp. 1630–1646, 2023.

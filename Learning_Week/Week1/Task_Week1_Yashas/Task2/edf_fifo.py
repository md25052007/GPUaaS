"""SUBTASK1"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def generate_jobs(seed=42, num_jobs=20, max_arrival=60):
    rng = np.random.default_rng(seed)
    jobs = []
    for i in range(num_jobs):
        arrival = int(rng.integers(0, max_arrival, endpoint=True))
        duration = int(rng.integers(2, 10, endpoint=True))
        slack = int(rng.integers(0, 20, endpoint=True))
        due_date = arrival + duration + slack

        jobs.append({
            "job_id": f"J{i + 1}",
            "arrival": arrival,
            "duration": duration,
            "due_date": due_date,
        })

    return jobs


jobs_seed42 = generate_jobs(seed=42, num_jobs=20, max_arrival=60)
print(pd.DataFrame(jobs_seed42).head())



"""SUBTASK2"""

def simulate_schedule(jobs, algorithm="FIFO"):
    algorithm = algorithm.upper()
    if algorithm not in ("FIFO", "EDF"):
        raise ValueError("Algorithm must be 'FIFO' or 'EDF'.")
    remaining = [{**job, "_order": idx} for idx, job in enumerate(jobs)]
    current_time = 0
    results = []

    while remaining:

        ready_jobs = [job for job in remaining if job["arrival"] <= current_time]

        if not ready_jobs:
            current_time = min(job["arrival"] for job in remaining)
            ready_jobs = [job for job in remaining if job["arrival"] <= current_time]

        if algorithm == "FIFO":
            chosen = min(ready_jobs, key=lambda j: (j["arrival"], j["_order"]))
        else:
            chosen = min(ready_jobs, key=lambda j: (j["due_date"], j["arrival"], j["_order"]))

        start_time = current_time
        completion_time = start_time + chosen["duration"]
        lateness = completion_time - chosen["due_date"]
        tardiness = max(0, lateness)

        results.append({
            "job_id": chosen["job_id"],
            "arrival": chosen["arrival"],
            "duration": chosen["duration"],
            "due_date": chosen["due_date"],
            "start_time": start_time,
            "completion_time": completion_time,
            "lateness": lateness,
            "tardiness": tardiness,
        })

        current_time = completion_time
        remaining.remove(chosen)

    return pd.DataFrame(results)

def compute_metrics(results_df):
    return {
        "Mean Lateness": float(results_df["lateness"].mean()),
        "Maximum Lateness": float(results_df["lateness"].max()),
        "Total Tardiness": float(results_df["tardiness"].sum()),
        "Number of Late Jobs": int((results_df["lateness"] > 0).sum()),
    }


"""SUBTASK3-USE 3 JOBS"""

test_jobs = [
    {"job_id": "A", "arrival": 0, "duration": 4, "due_date": 10},
    {"job_id": "B", "arrival": 0, "duration": 2, "due_date": 3},
    {"job_id": "C", "arrival": 0, "duration": 3, "due_date": 6},
]

fifo_test_df = simulate_schedule(test_jobs, "FIFO")
edf_test_df = simulate_schedule(test_jobs, "EDF")

fifo_test_metrics = compute_metrics(fifo_test_df)
edf_test_metrics = compute_metrics(edf_test_df)

print("=== FIFO Verification Schedule ===")
print(fifo_test_df[["job_id", "start_time", "completion_time", "due_date", "lateness", "tardiness"]])
print("FIFO Metrics:", fifo_test_metrics)

print("\n=== EDF Verification Schedule ===")
print(edf_test_df[["job_id", "start_time", "completion_time", "due_date", "lateness", "tardiness"]])
print("EDF Metrics:", edf_test_metrics)

assert fifo_test_metrics["Total Tardiness"] == 6, "FIFO Total Tardiness mismatch!"
assert fifo_test_metrics["Maximum Lateness"] == 3, "FIFO Max Lateness mismatch!"
assert edf_test_metrics["Total Tardiness"] == 0, "EDF Total Tardiness mismatch!"
assert edf_test_metrics["Maximum Lateness"] == -1, "EDF Max Lateness mismatch!"
print("\nAll verification checks passed!")


"""SUBTASK4"""

fifo_42_df = simulate_schedule(jobs_seed42, "FIFO")
edf_42_df = simulate_schedule(jobs_seed42, "EDF")

comparison_42 = pd.DataFrame({
    "FIFO": compute_metrics(fifo_42_df),
    "EDF": compute_metrics(edf_42_df),
})
print("=== Seed 42 Comparison ===")
print(comparison_42.round(2))

job_order = [job["job_id"] for job in jobs_seed42]
fifo_lateness = fifo_42_df.set_index("job_id").loc[job_order, "lateness"]
edf_lateness = edf_42_df.set_index("job_id").loc[job_order, "lateness"]

x = np.arange(len(job_order))
width = 0.38

plt.figure(figsize=(12, 5))
plt.bar(x - width / 2, fifo_lateness, width, label="FIFO", color="#4C54B0C0")
plt.bar(x + width / 2, edf_lateness, width, label="EDF", color="#DD8452")
plt.axhline(0, color="black", linewidth=0.9, linestyle="--")

plt.xticks(x, job_order)
plt.xlabel("Job ID")
plt.ylabel("Lateness (Completion Time - Due Date)")
plt.title("Lateness per Job: FIFO vs EDF (Seed 42)")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("seed42_lateness_comparison.png", dpi=150)
plt.show()



"""SUBTASK5"""
def run_multi_seed_experiment(seeds=range(100), num_jobs=20, max_arrival=60):
    fifo_records = []
    edf_records = []

    for seed in seeds:
        jobs = generate_jobs(seed=seed, num_jobs=num_jobs, max_arrival=max_arrival)

        fifo_m = compute_metrics(simulate_schedule(jobs, "FIFO"))
        edf_m = compute_metrics(simulate_schedule(jobs, "EDF"))

        fifo_m["seed"] = seed
        edf_m["seed"] = seed

        fifo_records.append(fifo_m)
        edf_records.append(edf_m)

    fifo_all = pd.DataFrame(fifo_records).set_index("seed")
    edf_all = pd.DataFrame(edf_records).set_index("seed")

    avg_summary = pd.DataFrame({
        "FIFO (Avg)": fifo_all.mean(),
        "EDF (Avg)": edf_all.mean(),
    })

    return fifo_all, edf_all, avg_summary

fifo_100, edf_100, avg_100 = run_multi_seed_experiment(seeds=range(100), num_jobs=20, max_arrival=60)

print("Average Metrics Across 100 Seeds (Arrival Range 0-60):- ")
print(avg_100.round(2))


print("\n Seeds Where FIFO Beat EDF (out of 100) for Each Metric:")
for metric in avg_100.index:
    fifo_wins = fifo_100.index[fifo_100[metric] < edf_100[metric]].tolist()
    print(f"{metric}: FIFO beat EDF on {len(fifo_wins)} seeds (e.g., first 5: {fifo_wins[:5]})")




"""SUBTASK6"""

arrival_ranges = [60, 120, 200]  
range_rows = []

for max_arr in arrival_ranges:
    _, _, avg_df = run_multi_seed_experiment(seeds=range(100), num_jobs=20, max_arrival=max_arr)

    for algo_col, algo_name in [("FIFO (Avg)", "FIFO"), ("EDF (Avg)", "EDF")]:
        row = {"Arrival Range": f"0-{max_arr}", "Algorithm": algo_name}
        row.update(avg_df[algo_col].to_dict())
        range_rows.append(row)

arrival_comparison_df = pd.DataFrame(range_rows)
print("=== Arrival-Time Range Comparison (100-Seed Averages) ===")
print(arrival_comparison_df.to_string(index=False, float_format=lambda x: f"{x:.2f}"))

metrics = ["Mean Lateness", "Maximum Lateness", "Total Tardiness", "Number of Late Jobs"]
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes = axes.flatten()

x = np.arange(len(arrival_ranges))
labels = [f"0-{r}" for r in arrival_ranges]
width = 0.35

for idx, metric in enumerate(metrics):
    fifo_vals = arrival_comparison_df[arrival_comparison_df["Algorithm"] == "FIFO"][metric].values
    edf_vals = arrival_comparison_df[arrival_comparison_df["Algorithm"] == "EDF"][metric].values

    axes[idx].bar(x - width / 2, fifo_vals, width, label="FIFO", color="#4C72B0")
    axes[idx].bar(x + width / 2, edf_vals, width, label="EDF", color="#DD8452")
    axes[idx].set_xticks(x)
    axes[idx].set_xticklabels(labels)
    axes[idx].set_title(metric)
    axes[idx].set_xlabel("Arrival-Time Range")
    axes[idx].grid(axis="y", alpha=0.3)
    axes[idx].legend()

plt.suptitle("FIFO vs EDF Across Different Arrival-Time Ranges (100-Seed Averages)", fontsize=13)
plt.tight_layout()
plt.savefig("arrival_range_comparison.png", dpi=150)
plt.show()

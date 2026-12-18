import pandas as pd

from Helpers.Generator import generate_jobs
from Helpers.Simulator import simulate
from Helpers.Metrics import calculate_metrics

all_results = []

for seed in range(100):

    jobs = generate_jobs(seed, 60)

    for algorithm in ["FIFO", "EDF"]:

        results = simulate(jobs, algorithm)
        metrics = calculate_metrics(results)

        metrics["Algorithm"] = algorithm
        metrics["Seed"] = seed

        all_results.append(metrics)


results_df = pd.DataFrame(all_results)

average_results = results_df.groupby("Algorithm")[
    ["Mean Lateness", "Maximum Lateness",
     "Total Tardiness", "Late Jobs"]
].mean()

print("Average results across 100 seeds:")
print(average_results)
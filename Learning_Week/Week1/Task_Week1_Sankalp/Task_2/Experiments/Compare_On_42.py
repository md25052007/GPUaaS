import pandas as pd
import matplotlib.pyplot as plt

from Helpers.Generator import generate_jobs
from Helpers.Simulator import simulate
from Helpers.Metrics import calculate_metrics

jobs = generate_jobs(42)

fifo_results = simulate(jobs, "FIFO")
edf_results = simulate(jobs, "EDF")

fifo_metrics = calculate_metrics(fifo_results)
edf_metrics = calculate_metrics(edf_results)

comparison = pd.DataFrame(
    [fifo_metrics, edf_metrics],
    index=["FIFO", "EDF"]
)

print(comparison)


fifo_df = pd.DataFrame(fifo_results)
edf_df = pd.DataFrame(edf_results)

plot_df = pd.merge(
    fifo_df[["Job", "Lateness"]],
    edf_df[["Job", "Lateness"]],
    on="Job",
    suffixes=("_FIFO", "_EDF")
)

plot_df.plot(
    x="Job",
    y=["Lateness_FIFO", "Lateness_EDF"],
    kind="bar",
    figsize=(12, 6)
)

plt.axhline(y=0, linestyle="--")
plt.xlabel("Job ID")
plt.ylabel("Lateness")
plt.title("FIFO vs EDF: Lateness per Job (Seed 42)")
plt.show()
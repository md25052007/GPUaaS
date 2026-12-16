import numpy as np

manual_scores = np.array([42.5,68.4,85,36,97.5])

rng = np.random.default_rng(seed=42)
random_scores = rng.uniform(low=0, high=100, size=manual_scores.shape)

mean_score = np.mean(manual_scores)
max_score = np.max(manual_scores)

print("Manual Scores:", manual_scores)
print("Random Scores:", random_scores)
print("Mean of Manual Scores:", mean_score)
print("Max of Manual Scores:", max_score)
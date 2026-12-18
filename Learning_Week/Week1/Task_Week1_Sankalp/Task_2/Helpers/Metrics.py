def calculate_metrics(results):

    lateness = [j["Lateness"] for j in results]
    tardiness = [j["Tardiness"] for j in results]

    return {
        "Mean Lateness": sum(lateness) / len(lateness),
        "Maximum Lateness": max(lateness),
        "Total Tardiness": sum(tardiness),
        "Late Jobs": sum(1 for x in tardiness if x > 0)
    }
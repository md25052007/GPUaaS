def simulate(jobs,algorithm):

    curr_time=0
    completed=[]
    remaining=jobs.copy()

    while remaining:
         
        available = [
            job for job in remaining
            if job.arrival <= curr_time
        ]

        if not available:
            curr_time = min(job.arrival for job in remaining)
            continue

        if algorithm == "FIFO":
            selected = min(
                available,
                key=lambda job: (job.arrival, job.job_id)
            )

        elif algorithm == "EDF":
            selected = min(
                available,
                key=lambda job: (job.due_date, job.arrival, job.job_id)
            )

        else:
            raise ValueError("Unknown scheduling algorithm")

        curr_time += selected.duration

        completion = curr_time
        lateness = completion - selected.due_date
        tardiness = max(0, lateness)

        completed.append({
            "Job": selected.job_id,
            "Arrival": selected.arrival,
            "Duration": selected.duration,
            "Due Date": selected.due_date,
            "Completion": completion,
            "Lateness": lateness,
            "Tardiness": tardiness
        })

        remaining.remove(selected)

    return completed
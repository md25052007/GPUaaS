import numpy as np
from .Job import Job

def generate_jobs(seed=42,max_arrival=60,n=20):

    rng=np.random.default_rng(seed)

    jobs=[]

    for i in range(n):
        arrival = rng.integers(0,max_arrival+1)
        duration = rng.integers(2, 11)
        slack = rng.integers(0, 21)
        due_date=arrival+duration+slack
        job_id=i+1

        job = Job(
            job_id=job_id,
            arrival=arrival,
            duration=duration,
            due_date=due_date
        )

        jobs.append(job)

    return jobs
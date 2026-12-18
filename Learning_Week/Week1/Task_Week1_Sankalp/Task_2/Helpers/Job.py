from dataclasses import dataclass

@dataclass
class Job:
    job_id: int
    arrival: int
    duration: int
    due_date: int


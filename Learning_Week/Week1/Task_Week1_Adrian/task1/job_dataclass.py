from dataclasses import dataclass
from typing import Any, Self


@dataclass
class Job:

    job_id: str
    arrival: int
    duration: int
    deadline: int

    def is_late(self, completion_time: int) -> bool:

        return self.deadline < completion_time

    def late_penalty(self, completion_time: int, penalty_rate: float) -> float:

        if (not self.is_late(completion_time)):

            return 0

        else:

            return (completion_time - self.deadline) * penalty_rate

    def to_dict(self) -> dict[str, Any]:

        return {
            "id": self.job_id,
            "arrival": self.arrival,
            "duration": self.duration,
            "deadline": self.deadline
        }

    @classmethod
    def from_dict(cls, job_dict: dict[str, Any]) -> Self:

        return cls(**job_dict)




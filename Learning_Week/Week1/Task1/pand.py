from dataclasses import dataclass, asdict
import pandas as pd

@dataclass
class Employee:
    emp_id: str
    name: str
    department: str
    salary: float

employees = [
    Employee("E101", "abc", "Engineering", 95000),
    Employee("E102", "def", "Marketing", 68000),
    Employee("E103", "ghi", "Engineering", 112000),
    Employee("E104", "jko", "Finance", 82000),
]

df = pd.DataFrame([asdict(e) for e in employees])
df_sorted = df.sort_values(by="salary", ascending=False)
df_filtered = df_sorted[df_sorted["salary"] >= 80000]
df_filtered.to_csv("filtered_employees.csv", index=False)

print(df_filtered)
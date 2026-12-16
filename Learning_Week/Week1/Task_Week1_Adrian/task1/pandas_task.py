import pandas as pd

from task1.job_dataclass import Job

# For this task I am going to use the job dataclass I defined.

if __name__ == "__main__":

    job_list: list[Job] = [Job("J1", 0, 5, 4), Job("J2", 0, 3, 12), Job("J3", 7, 15, 20), Job("J4", 20, 5, 30), Job("J5", 16, 5, 27)]

    job_dataframe: pd.DataFrame = pd.DataFrame(job_list)

    # First I will print the dataframe.

    print("The full dataframe:")

    print(job_dataframe)

    # Now I am sorting this based on arrival time and dealine.

    print("Dataframe sorted based on arrival time:")

    job_dataframe.sort_values(by=["arrival", "deadline"])

    print(job_dataframe)

    # I am filtering the dataframe. Only jobs with deadline before 10 are shown.

    print("Dataframe with jobs having deadline before 10:")

    filtered_job_dataframe: pd.DataFrame = job_dataframe[job_dataframe["deadline"] < 10]

    print(filtered_job_dataframe)

    job_dataframe.to_csv("jobs.csv", index=False)
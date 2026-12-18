**ANSWER 1:**

EDF performed better overall, especially when it came to reducing lateness.
EDF had lower mean lateness, maximum lateness and total tardiness. However, FIFO had slightly fewer late jobs on average.
This means EDF was generally better at reducing how late jobs finished, even though it did not always reduce the number of jobs that missed their deadlines.

**ANSWER 2:**

FIFO performed slightly better in the number of late jobs on seed 42
The differences were relatively small. This can happen because FIFO sometimes processes jobs in an order that happens to align well with their deadlines.

**ANSWER3**

Increasing the arrival-time range from 0–60 to 0–200 improved scheduling performance significantly.

**CONCLUSION**

Based on the experiments, EDF performed better than FIFO in most lateness-related metrics, particularly when jobs arrived within a shorter time range.

However, FIFO occasionally performed better on individual metrics, such as the number of late jobs.

Another important observation was that the arrival-time range had a major impact on performance.

Overall, EDF was the better choice for this workload, especially when the goal was to minimize lateness and total tardiness.

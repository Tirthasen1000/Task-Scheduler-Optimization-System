import pandas as pd
import os


def generate_report(result):

    os.makedirs("outputs", exist_ok=True)

    completed = result["completed"]

    rows = []

    for task in completed:

        rows.append(
            {
                "Task": task.name,
                "Priority": task.priority,
                "Deadline": task.deadline,
                "Execution Time": task.execution_time,
                "Profit": task.profit
            }
        )

    df = pd.DataFrame(rows)

    df.to_csv(
        "outputs/schedule_report.csv",
        index=False
    )

    with open(
        "outputs/performance_summary.txt",
        "w"
    ) as file:

        file.write(
            f"Completed Tasks: {len(result['completed'])}\n"
        )

        file.write(
            f"Missed Tasks: {len(result['missed'])}\n"
        )

        file.write(
            f"Total Profit: {result['profit']}\n"
        )
from src.task import Task
from src.scheduler import TaskScheduler
from src.report_generator import generate_report
from src.timeline import generate_timeline


tasks = [

    Task(
        "Project Report",
        10,
        2,
        1,
        120
    ),

    Task(
        "Assignment",
        8,
        4,
        1,
        100
    ),

    Task(
        "Coding Practice",
        7,
        5,
        2,
        90
    ),

    Task(
        "Resume Update",
        6,
        3,
        1,
        70
    ),

    Task(
        "Research",
        5,
        4,
        3,
        60
    )

]


scheduler = TaskScheduler(tasks)

result = scheduler.optimize_schedule()

timeline = generate_timeline(
    result["completed"]
)

generate_report(result)

print("\nTASK SCHEDULER OPTIMIZATION SYSTEM\n")

print("Completed Tasks\n")

for i, task in enumerate(
        result["completed"],
        start=1
):
    print(f"{i}. {task.name}")

print("\nMissed Tasks\n")

for task in result["missed"]:
    print(task.name)

print(
    f"\nTotal Profit: {result['profit']}"
)

print("\nExecution Timeline\n")

for item in timeline:

    print(
        f"{item['task']} | "
        f"Start={item['start']} "
        f"End={item['end']}"
    )

print(
    "\nReports saved in outputs/"
)
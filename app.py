import streamlit as st

from src.task import Task
from src.scheduler import TaskScheduler

st.set_page_config(
    page_title="Task Scheduler",
    layout="wide"
)

st.title(
    "📅 Task Scheduler Optimization System"
)

task_name = st.text_input(
    "Task Name"
)

priority = st.number_input(
    "Priority",
    min_value=1,
    max_value=10,
    value=5
)

deadline = st.number_input(
    "Deadline",
    min_value=1,
    value=3
)

execution_time = st.number_input(
    "Execution Time",
    min_value=1,
    value=1
)

profit = st.number_input(
    "Profit",
    min_value=0,
    value=50
)

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if st.button("Add Task"):

    st.session_state.tasks.append(

        Task(
            task_name,
            priority,
            deadline,
            execution_time,
            profit
        )
    )

st.subheader("Current Tasks")

for task in st.session_state.tasks:

    st.write(
        f"{task.name} | "
        f"P={task.priority} | "
        f"D={task.deadline} | "
        f"T={task.execution_time} | "
        f"Profit={task.profit}"
    )

if st.button(
        "Generate Optimized Schedule"
):

    scheduler = TaskScheduler(
        st.session_state.tasks
    )

    result = scheduler.optimize_schedule()

    st.subheader(
        "Completed Tasks"
    )

    for task in result["completed"]:
        st.success(task.name)

    st.subheader(
        "Missed Tasks"
    )

    for task in result["missed"]:
        st.error(task.name)

    st.metric(
        "Total Profit",
        result["profit"]
    )
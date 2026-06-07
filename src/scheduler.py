import heapq


class TaskScheduler:

    def __init__(self, tasks):
        self.tasks = tasks

    def optimize_schedule(self):

        tasks = sorted(
            self.tasks,
            key=lambda x: (
                x.deadline,
                -x.priority,
                -x.profit
            )
        )

        current_time = 0

        completed = []
        missed = []

        total_profit = 0

        heap = []

        for task in tasks:

            heapq.heappush(
                heap,
                (
                    -task.priority,
                    task.deadline,
                    task.name,
                    task
                )
            )

        while heap:

            _, _, _, task = heapq.heappop(heap)

            if current_time + task.execution_time <= task.deadline:

                completed.append(task)

                current_time += task.execution_time

                total_profit += task.profit

            else:

                missed.append(task)

        return {
            "completed": completed,
            "missed": missed,
            "profit": total_profit
        }
def validate_task(task):
    """
    Validate task values.
    """

    if task.priority < 1:
        return False

    if task.deadline < 1:
        return False

    if task.execution_time < 1:
        return False

    if task.profit < 0:
        return False

    return True
import pandas as pd
import numpy as np

from app.models.task import Task


def get_task_analytics(user_id):

    tasks = Task.query.filter_by(user_id=user_id).all()

    data = []

    for task in tasks:

        data.append({
            "title": task.title,
            "priority": task.priority,
            "status": task.status
        })

    df = pd.DataFrame(data)

    total_tasks = len(df)

    if total_tasks == 0:

        return {
            "total_tasks": 0,
            "completed_tasks": 0,
            "pending_tasks": 0,
            "completion_percentage": 0
        }

    completed_tasks = len(
        df[df["status"] == "Completed"]
    )

    pending_tasks = len(
        df[df["status"] == "Pending"]
    )

    completion_percentage = np.round(
        (completed_tasks / total_tasks) * 100,
        2
    )

    return {
        "total_tasks": int(total_tasks),
        "completed_tasks": int(completed_tasks),
        "pending_tasks": int(pending_tasks),
        "completion_percentage": float(completion_percentage)
    }
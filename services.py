from models import tasks


def send_notification(title):
    print("Sending notification:", title)


def create_task(title):
    send_notification(title)   # dependency

    task = {
        "id": len(tasks) + 1,
        "title": title
    }

    tasks.append(task)   # ✅ important
    return task


def get_tasks():
    return tasks


def get_task(task_id):
    if task_id < 0:
        raise ValueError("Invalid ID")

    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)   # ✅ in-place modification
            return True
    return False
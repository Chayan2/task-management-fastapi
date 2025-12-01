from app import crud


def create_task_service(db, task):
    return crud.create_task(db, task)


def get_tasks_service(db, skip, limit):
    return crud.get_tasks(db, skip, limit)


def update_task_service(db, task, update):
    return crud.update_task(db, task, update)


def delete_task_service(db, task):
    return crud.delete_task(db, task)

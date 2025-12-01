from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from app import schemas, services, crud, models
from app.database import async_engine
from app.deps import get_db
import asyncio

app = FastAPI(title="Task Service (Microservice)")


#HEALTH CHECK
@app.get("/health")
async def health():
    return {"status": "OK"}


@app.get("/")
async def home():
    return {"status": "Welcome"}


#CREATE TASK
@app.post("/tasks", response_model=schemas.TaskResponse)
async def create_task(
    task: schemas.TaskCreate,
    db: AsyncSession = Depends(get_db)
):
    return await services.create_task_service(db, task)


#GET TASKS (PAGINATION)
@app.get("/tasks", response_model=list[schemas.TaskResponse])
async def get_tasks(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, le=100),
    db: AsyncSession = Depends(get_db)
):
    print("called")
    skip = (page - 1) * page_size

    # ✅ NON BLOCKING SLEEP
    await asyncio.sleep(5)

    return await services.get_tasks_service(db, skip, page_size)


#UPDATE TASK
@app.patch("/tasks/{task_id}", response_model=schemas.TaskResponse)
async def update_task(
    task_id: UUID,
    update: schemas.TaskUpdate,
    db: AsyncSession = Depends(get_db)
):
    task = await crud.get_task_by_id(db, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return await services.update_task_service(db, task, update)


# DELETE TASK
@app.delete("/tasks/{task_id}")
async def delete_task(
    task_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    task = await crud.get_task_by_id(db, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    await services.delete_task_service(db, task)

    return {"detail": "Deleted successfully"}

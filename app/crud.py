from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from app import models, schemas


async def create_task(db: AsyncSession, task: schemas.TaskCreate):
    db_task = models.Task(**task.model_dump())
    db.add(db_task)
    await db.commit()
    await db.refresh(db_task)
    return db_task


async def get_tasks(db: AsyncSession, skip: int = 0, limit: int = 10):
    result = await db.execute(
        select(models.Task).offset(skip).limit(limit)
    )
    return result.scalars().all()


async def get_task_by_id(db: AsyncSession, task_id: UUID):
    result = await db.execute(
        select(models.Task).filter(models.Task.id == task_id)
    )
    return result.scalar_one_or_none()


async def update_task(db: AsyncSession, task, update: schemas.TaskUpdate):
    if update.title:
        task.title = update.title
    if update.status:
        task.status = update.status

    await db.commit()
    await db.refresh(task)
    return task


async def delete_task(db: AsyncSession, task):
    await db.delete(task)
    await db.commit()

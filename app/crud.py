from sqlalchemy.orm import Session
from . import models, schemas

def get_tasks(db: Session, user_email: str):
    return db.query(models.Task).filter(models.Task.user_email == user_email).all()

def create_task(db: Session, task: schemas.TaskCreate, user_email: str):
    db_task = models.Task(**task.model_dump(), user_email=user_email)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def update_task(db: Session, task_id: int, task: schemas.TaskCreate, user_email: str):
    db_task = db.query(models.Task).filter(models.Task.id == task_id, models.Task.user_email == user_email).first()
    if not db_task:
        return None
    for key, value in task.model_dump().items():
        setattr(db_task, key, value)
    db.commit()
    db.refresh(db_task)
    return db_task

def delete_task(db: Session, task_id: int, user_email: str):
    db_task = db.query(models.Task).filter(models.Task.id == task_id, models.Task.user_email == user_email).first()
    if db_task:
        db.delete(db_task)
        db.commit()
        return True
    return False
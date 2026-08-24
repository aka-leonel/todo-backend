from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import engine, Base, get_db
from . import schemas, crud, auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="To-Do API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/auth/mock-google", tags=["Auth"])
def mock_google_login(user_data: schemas.MockGoogleLogin):
    token = auth.create_access_token({"email": user_data.email, "name": user_data.name})
    return {"access_token": token, "token_type": "bearer", "user": user_data}

@app.get("/api/tasks", response_model=list[schemas.TaskResponse], tags=["Tasks"])
def read_tasks(db: Session = Depends(get_db), current_user: str = Depends(auth.get_current_user)):
    return crud.get_tasks(db, user_email=current_user)

@app.post("/api/tasks", response_model=schemas.TaskResponse, tags=["Tasks"])
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db), current_user: str = Depends(auth.get_current_user)):
    return crud.create_task(db, task, user_email=current_user)

@app.put("/api/tasks/{task_id}", response_model=schemas.TaskResponse, tags=["Tasks"])
def update_task(task_id: int, task: schemas.TaskCreate, db: Session = Depends(get_db), current_user: str = Depends(auth.get_current_user)):
    updated_task = crud.update_task(db, task_id, task, user_email=current_user)
    if not updated_task:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return updated_task

@app.delete("/api/tasks/{task_id}", tags=["Tasks"])
def delete_task(task_id: int, db: Session = Depends(get_db), current_user: str = Depends(auth.get_current_user)):
    success = crud.delete_task(db, task_id, user_email=current_user)
    if not success:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return {"message": "Tarea eliminada exitosamente"}
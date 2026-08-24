from pydantic import BaseModel
from typing import Optional

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = "pendiente"

class TaskCreate(TaskBase):
    pass

class TaskResponse(TaskBase):
    id: int
    user_email: str

    class Config:
        from_attributes = True

class MockGoogleLogin(BaseModel):
    email: str
    name: str
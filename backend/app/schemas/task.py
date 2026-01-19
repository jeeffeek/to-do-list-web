from pydantic import BaseModel
from datetime import datetime
from enum import Enum


class TaskStatus(str, Enum):
    pendente = "pendente"
    concluida = "concluida"


class TaskCreate(BaseModel):
    titulo: str
    descricao: str


class TaskUpdate(BaseModel):
    titulo: str
    descricao: str
    status: TaskStatus


class TaskResponse(BaseModel):
    id: int
    titulo: str
    descricao: str
    status: TaskStatus
    data_criacao: datetime

    class Config:
        from_attributes = True

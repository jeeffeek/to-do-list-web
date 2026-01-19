from sqlalchemy import Column, Integer, String, DateTime, Enum
from datetime import datetime
import enum

from app.database.base import Base


class TaskStatus(str, enum.Enum):
    pendente = "pendente"
    concluida = "concluida"


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    descricao = Column(String, nullable=False)
    status = Column(Enum(TaskStatus), default=TaskStatus.pendente)
    data_criacao = Column(DateTime, default=datetime.utcnow)

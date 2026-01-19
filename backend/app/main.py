from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.session import engine
from app.database.base import Base
from app.api.v1.routes import tasks

app = FastAPI(
    title="To-do API",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Cria as tabelas (pois inicialmente o banco está vazio)
@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

# Rotas
app.include_router(
    tasks.router,
    prefix="/api/v1"
)

from fastapi import FastAPI

from app.database import engine
from app.models import Base
from app.routes import users, auth, tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Manager API")

# Rotas
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(tasks.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Task Manager API!"}
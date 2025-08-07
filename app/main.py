from fastapi import FastAPI
from app.api.tasks_router import router as tasks_router
from app.api.users_router import router as users_router
app = FastAPI()

app.include_router(users_router)
app.include_router(tasks_router)

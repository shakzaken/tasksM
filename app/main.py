from contextlib import asynccontextmanager

from fastapi import FastAPI
from redis import Redis

from app.api.tasks_router import router as tasks_router
from app.api.users_router import router as users_router
from app.db.redis import init_redis, close_redis

redis_client :Redis = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_redis()
    try:
        yield
    finally:
        await close_redis()


app = FastAPI(lifespan= lifespan)

app.include_router(users_router)
app.include_router(tasks_router)

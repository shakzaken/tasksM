from redis.asyncio import Redis

redis_client: Redis = None

async def init_redis(url: str = "redis://localhost:6379/0",decode_responses: bool = True) -> None:
    global redis_client
    redis_client = Redis.from_url(url,decode_responses=decode_responses)
    await redis_client.set("health:ping","ok",ex=60)

async def close_redis() -> None:
    global redis_client
    if redis_client is not None:
        await redis_client.close()
        await redis_client.connection_pool.disconnect()
        redis_client = None

def get_redis() -> Redis:
    if redis_client is None:
        raise RuntimeError("Redis client is not initialized")
    return redis_client


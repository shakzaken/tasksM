from operator import truediv

from pydantic_settings import BaseSettings

class RedisConfig(BaseSettings):
    REDIS_URL : str = "redis://localhost:6379/0"
    REDIS_DECODE_RESPONSE: bool = True
    REDIS_SOCKET_TIMEOUT: float = 5.0
    REDIS_HEALTH_KEY: str = "health:ping"

redis_config = RedisConfig()
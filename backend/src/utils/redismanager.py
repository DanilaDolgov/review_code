from src.config import settings

import redis.asyncio as redis


class RedisManager:
    def __init__(self):
        self._url: str = settings.REDIS_URL
        self._client: redis.Redis | None = None

    async def __aenter__(self):
        self._client = redis.from_url(self._url, decode_responses=True)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self._client:
            await self._client.close()


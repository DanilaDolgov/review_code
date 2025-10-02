from src.utils.dbmanager import DBManager
from src.config import async_session_maker

from typing import AsyncGenerator, Annotated
from fastapi import Depends

from src.utils.redismanager import RedisManager

def get_db_manager():
    return DBManager(session_factory=async_session_maker)

async def get_db():
    async with get_db_manager() as db:
        yield db


DBDep = Annotated[DBManager, Depends(get_db)]



async def get_redis_client():
    async with RedisManager() as session:
        yield session

RC = Annotated[RedisManager, Depends(get_redis_client)]
from src.schemas import VisitAdd
from src.utils.celery_settings import celery_app

from datetime import date
import asyncio
from src.utils.redismanager import RedisManager
from src.dependencies.depends import get_db_manager



redis_manager = RedisManager()

@celery_app.task
def flush_visits_to_db():
    async def _flush():
        async with redis_manager as client:
            visits = await client.get("visits_counter")
            visits_count = int(visits or 0)

            async with get_db_manager() as db:
                today = date.today()
                await db.visit.add_one(VisitAdd(date=today, counter=visits_count))

                await db.commit()

            await client.set("visits_counter", 0)

    asyncio.run(_flush())

from fastapi import APIRouter, Depends
from async_lru import alru_cache

from core.database.repositories.blog import BlogRepository
from core.api.dependencies.depends import get_blog_repository

from src.dependencies.depends import DBDep

router = APIRouter()


@alru_cache()
@router.get("/get_blogs")
async def get_blogs(db: DBDep):
    """
    Get blogs counter

    :return: blogs counter
    """
    return {"status": 200, "blogs": await db.blog.get_all()}

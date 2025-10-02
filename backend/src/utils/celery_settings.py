from src.config import settings

from celery import Celery



celery_app = Celery(
    "tasks",
    broker=settings.celery_broker,
    backend=settings.celery_backend
)


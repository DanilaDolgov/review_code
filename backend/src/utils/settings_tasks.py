from src.tasks.tasks import celery_app

from celery.schedules import crontab

celery_app.conf.beat_schedule = {
    "flush-visits-every-midnight": {
        "task": "app.celery_worker.flush_visits_to_db",
        "schedule": crontab(minute=0, hour=0),  # каждый день в 00:00
    },
}
celery_app.conf.timezone = "UTC"
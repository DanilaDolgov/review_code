from src.dependencies.depends import RC

from fastapi import APIRouter


router = APIRouter()

@router.get("/get_visits")
async def get_visits(client: RC):
    visits = await client.get("visits_counter")
    return {"visits": int(visits or 0)}

@router.post("/increment_visits")
async def increment_visits(client: RC):
    await client.incr("visits_counter")
    return {"message": "Incremented visits"}
from typing import Optional
from pydantic import BaseModel, ConfigDict


class BlogAdd(BaseModel):
    title: str
    content: str
    image_uri: Optional[str] = None


class Blog(BlogAdd):
    id: int

    model_config = ConfigDict(from_attributes=True)

class BlogRead(BaseModel):
    id: int
    title: str
    content: str
    image_uri: Optional[str] = None
    created_at: str


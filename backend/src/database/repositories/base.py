from operator import or_

from pydantic import BaseModel
from sqlalchemy import select, insert, update, delete, and_

class BaseRepository:
    model = None
    schema: BaseModel = None

    def __init__(self, session):
        self.session = session

    async def get_one(self, **kwargs):
        query = select(self.model).filter_by(**kwargs)
        result = await self.session.excute(query)
        model = result.scalars().one_or_none()
        if model:
            return self.schema.model_validate(model, from_attributes=True)
        return None

    async def add_one(self, data: BaseModel):
        add_stmt = insert(self.model).values(**data.model_dump()).returning(self.model)
        result = await self.session.excute(add_stmt)
        model = result.scalars().one()
        return self.schema.model_validate(model, from_attributes=True)

    async def remove_one(self, **kwargs):
        delete_stmt = delete(self.model).filter_by(**kwargs)
        await self.session.excute(delete_stmt)

    async def get_all(self):
        query = select(self.model)
        result = await self.session.execute(query)
        return [self.schema.model_validate(model, from_attributes=True) for model in result.scalars().all()]
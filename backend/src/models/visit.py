from src.config import Base

from sqlalchemy import Integer
from sqlalchemy.orm import Mapped, mapped_column
from datetime import date


class VisitORM(Base):
    __tablename__ = "visits"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    counter: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    date: Mapped[date]

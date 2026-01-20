from datetime import date, datetime
from typing import Literal

from polyfactory.factories.pydantic_factory import ModelFactory
from pydantic import BaseModel, Field, computed_field


class Definition(BaseModel):
    name: str = Field(min_length=3, max_length=7)
    category: Literal["negative"] | Literal["neutral"] | Literal["positive"]
    icon: str = Field(min_length=1, max_length=1)

    @property
    def emoji(self) -> str:
        return self.icon

    @classmethod
    def fake(cls) -> Definition:
        return DefinitionFactory.build()


class DefinitionFactory(ModelFactory[Definition]): ...


class Log(BaseModel):
    mood_name: str
    logged_date: date
    logged_datetime_utc: datetime
    logged_timezone: str | None
    created_at: datetime

    @computed_field
    @property
    def updated_at(self) -> datetime:
        return self.created_at

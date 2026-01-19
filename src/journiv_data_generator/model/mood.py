from datetime import date, datetime

from pydantic import BaseModel, computed_field


class Definition(BaseModel):
    name: str
    category: str
    icon: str
    emoji: str


class Log(BaseModel):
    mood_name: str
    logged_date: date
    logged_datetime_utc: datetime
    logged_timezone: str
    created_at: datetime

    @computed_field
    @property
    def updated_at(self) -> datetime:
        return self.created_at

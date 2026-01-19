from datetime import date, datetime

from pydantic import BaseModel

from . import mood
from .media import Media


class Entry(BaseModel):
    title: str | None = None
    content: str | None = None
    entry_date: date
    entry_datetime_utc: datetime
    entry_timezone: str
    is_pinned: bool = False
    tags: list[str]
    media: list[Media]
    mood_log: mood.Log

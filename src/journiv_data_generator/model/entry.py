import random
from datetime import date, datetime

import pytz
from faker import Faker
from pydantic import BaseModel, computed_field

from . import mood
from .media import Media

fake = Faker()


class Entry(BaseModel):
    title: str | None = None
    content: str | None = None
    entry_date: date
    entry_datetime_utc: datetime
    entry_timezone: str | None
    is_pinned: bool = False
    tags: list[str]
    media: list[Media]
    mood_log: mood.Log

    @computed_field
    @property
    def word_count(self) -> int:
        return len(self.content.split()) if self.content else 0

    @computed_field
    @property
    def created_at(self) -> datetime:
        return self.entry_datetime_utc

    @computed_field
    @property
    def updated_at(self) -> datetime:
        return self.entry_datetime_utc

    @classmethod
    def fake(
        cls,
        entry_date: date,
        timezone: str,
        tags: list[str],
        mood_name: str,
    ) -> Entry:
        title = fake.text(max_nb_chars=25) if random.randint(0, 1) else None
        content = (
            fake.text(max_nb_chars=1000) if not title or random.randint(0, 1) else None
        )

        tzinfo = pytz.timezone(timezone)
        entry_datetime_utc = datetime.combine(
            entry_date,
            fake.time_object(
                datetime(entry_date.year, entry_date.month, entry_date.day, 23, 59, 59)
            ),
            tzinfo,
        )

        return Entry(
            title=title,
            content=content,
            entry_date=entry_date,
            entry_datetime_utc=entry_datetime_utc,
            entry_timezone=timezone,
            tags=tags,
            media=[],
            mood_log=mood.Log(
                mood_name=mood_name,
                logged_date=entry_date,
                logged_datetime_utc=entry_datetime_utc,
                logged_timezone=timezone,
                created_at=entry_datetime_utc,
            ),
        )

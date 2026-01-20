import hashlib
import random
import uuid
from datetime import date, datetime
from pathlib import Path

import pytz
from faker import Faker
from pydantic import BaseModel, PositiveInt, computed_field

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
        root_dir: Path,
        entry_date: date,
        timezone: str,
        tags: list[str],
        mood_name: str,
        media_ratio: float,
        min_entry_media: PositiveInt,
        max_entry_media: PositiveInt,
        min_media_width: PositiveInt,
        max_media_width: PositiveInt,
        min_media_height: PositiveInt,
        max_media_height: PositiveInt,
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

        media = []
        if random.random() < media_ratio:
            content = content + "\n\n" if content else ""
            for _ in range(random.randint(min_entry_media, max_entry_media)):
                media_id = uuid.uuid4()
                image_format = random.choice(["png", "jpeg"])
                image_name = "image." + image_format
                image_path = Path("media") / f"{media_id}_{image_name}"

                image_width = random.randint(min_media_width, max_media_width)
                image_height = random.randint(min_media_height, max_media_height)
                image_data = fake.image((image_width, image_height), image_format)

                full_path = root_dir / image_path
                full_path.parent.mkdir(parents=True, exist_ok=True)
                with open(full_path, "w+b") as file:
                    file.write(image_data)

                content += f"![[media:{media_id}]]\n\n"
                media.append(
                    Media(
                        filename=image_name,
                        file_path=image_path,
                        media_type="image",
                        file_size=len(image_data),
                        mime_type="image/" + image_format,
                        checksum=hashlib.sha256(image_data).hexdigest(),
                        file_metadata=None,
                        width=image_width,
                        height=image_height,
                        duration=None,
                        created_at=entry_datetime_utc,
                    )
                )

        return Entry(
            title=title,
            content=content,
            entry_date=entry_date,
            entry_datetime_utc=entry_datetime_utc,
            entry_timezone=timezone,
            tags=tags,
            media=media,
            mood_log=mood.Log(
                mood_name=mood_name,
                logged_date=entry_date,
                logged_datetime_utc=entry_datetime_utc,
                logged_timezone=timezone,
                created_at=entry_datetime_utc,
            ),
        )

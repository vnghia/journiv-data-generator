from datetime import datetime
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, PositiveInt, computed_field


class Media(BaseModel):
    filename: str
    file_path: Path
    media_type: Literal["image"]
    file_size: PositiveInt
    mime_type: str
    checksum: str
    file_metadata: str | None = None
    width: PositiveInt | None = None
    height: PositiveInt | None = None
    duration: PositiveInt | None = None
    created_at: datetime

    @computed_field
    @property
    def updated_at(self) -> datetime:
        return self.created_at

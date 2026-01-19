from datetime import datetime
from pathlib import Path
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field, PositiveInt, computed_field


class Media(BaseModel):
    id: UUID = Field(exclude=True)

    filename: str
    file_path: Path
    media_type: Literal["image"]
    file_size: PositiveInt
    mime_type: str
    checksum: str
    file_metadata: str
    width: PositiveInt | None = None
    height: PositiveInt | None = None
    duration: PositiveInt | None = None
    created_at: datetime

    @computed_field
    @property
    def updated_at(self) -> datetime:
        return self.created_at

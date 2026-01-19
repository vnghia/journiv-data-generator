from pydantic import BaseModel

from . import mood
from .entry import Entry
from .media import Media as Media


class Model(BaseModel):
    entries: list[Entry]
    mood_definitions: list[mood.Definition]

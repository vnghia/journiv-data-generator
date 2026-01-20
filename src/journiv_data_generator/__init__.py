import random
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Annotated

import typer
from dateutil import rrule
from faker import Faker
from loguru import logger
from pydantic import PositiveInt

from .file import File
from .model import Model, mood
from .model.entry import Entry

fake = Faker()
app = typer.Typer()


@app.command()
def generate(
    input_path: Annotated[
        Path,
        typer.Option(
            exists=True,
            file_okay=True,
            dir_okay=False,
            readable=True,
            resolve_path=True,
        ),
    ] = Path.cwd() / "data/journiv.zip",
    output_path: Annotated[Path, typer.Option(writable=True)] = Path.cwd()
    / "data/journiv.output.zip",
    min_mood: PositiveInt = 5,
    max_mood: PositiveInt = 10,
    min_tag: PositiveInt = 20,
    max_tag: PositiveInt = 50,
    start_date: datetime = datetime.now() - timedelta(days=365 * 6),
    end_date: datetime = datetime.now() - timedelta(days=365 * 1),
    timezone: str = "UTC",
    fill_ratio: float = 0.95,
    min_entry_tag: PositiveInt = 1,
    max_entry_tag: PositiveInt = 3,
) -> None:
    file = File(input_path)

    mood_definitions = [
        mood.Definition.fake() for _ in range(random.randint(min_mood, max_mood))
    ]
    tags = [fake.name() for _ in range(random.randint(min_tag, max_tag))]

    entries = [
        Entry.fake(
            entry_date.date(),
            timezone,
            random.sample(tags, random.randint(min_entry_tag, max_entry_tag)),
            mood_name=random.choice(mood_definitions).name,
        )
        for entry_date in rrule.rrule(rrule.DAILY, dtstart=start_date, until=end_date)
        if random.random() <= fill_ratio
    ]

    file.append_model(
        Model(entries=entries, mood_definitions=mood_definitions)
    ).to_path(output_path)


def main() -> None:
    logger.remove()
    logger.add(sys.stderr, backtrace=True, diagnose=True)
    app()

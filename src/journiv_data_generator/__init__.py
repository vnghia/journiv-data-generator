import random
from datetime import datetime, timedelta
from pathlib import Path
from typing import Annotated

import typer
from loguru import logger
from pydantic import PositiveInt

from .file import File
from .model import mood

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
    start_date: datetime = datetime.now() - timedelta(days=365 * 5),
    end_date: datetime = datetime.now() - timedelta(days=365 * 10),
    min_mood: PositiveInt = 5,
    max_mood: PositiveInt = 10,
) -> None:
    file = File(input_path)
    mood_definitions = [
        mood.Definition.fake() for _ in range(random.randint(min_mood, max_mood))
    ]


def main() -> None:
    app()

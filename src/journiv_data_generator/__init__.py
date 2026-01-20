from datetime import datetime, timedelta
from pathlib import Path
from typing import Annotated

import typer

from .file import File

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
) -> None:
    file = File(input_path)


def main() -> None:
    app()

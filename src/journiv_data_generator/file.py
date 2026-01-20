import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Self
from zipfile import ZipFile

from .model import Model


class File:
    def __init__(self, path: Path) -> None:
        self.__dir = TemporaryDirectory()
        self.root = Path(self.__dir.name)
        ZipFile(path).extractall(self.root)

        with open(self.root / "data.json", "r") as data_file:
            self.data = json.load(data_file)

    def append_model(self, model: Model) -> Self:
        self.data["journals"][0]["entries"] += [
            data.model_dump(mode="json") for data in model.entries
        ]
        self.data["mood_definitions"] += [
            data.model_dump(mode="json") for data in model.mood_definitions
        ]
        return self

    def to_path(self, path: Path) -> None:
        with open(self.root / "data.json", "w") as data_file:
            json.dump(self.data, data_file, ensure_ascii=False)
        shutil.make_archive(
            path.with_suffix("").as_posix(),
            format="zip",
            root_dir=self.root,
            base_dir=self.root,
        )

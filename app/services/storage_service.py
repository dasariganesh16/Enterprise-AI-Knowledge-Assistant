from pathlib import Path
from uuid import uuid4
import shutil

from fastapi import UploadFile


class StorageService:
    UPLOAD_DIR = Path("uploads")

    @classmethod
    def save(cls, file: UploadFile) -> str:
        cls.UPLOAD_DIR.mkdir(exist_ok=True)

        extension = Path(file.filename).suffix

        filename = f"{uuid4()}{extension}"

        path = cls.UPLOAD_DIR / filename

        with path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return str(path)

    @classmethod
    def delete(cls, path: str) -> None:
        file_path = Path(path)

        if file_path.exists():
            file_path.unlink()
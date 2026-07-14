from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.user import User
from app.services.storage_service import StorageService
from sqlalchemy import select

class DocumentService:

    @staticmethod
    def create(
        db: Session,
        file: UploadFile,
        user: User,
    ) -> Document:

        storage_path = StorageService.save(file)

        document = Document(
            filename=file.filename,
            storage_path=storage_path,
            user_id=user.id,
        )

        db.add(document)
        db.commit()
        db.refresh(document)

        return document
    @staticmethod
    def get_all(
        db: Session,
        user: User,
    ) -> list[Document]:

        statement = (
            select(Document)
            .where(Document.user_id == user.id)
        )

        result = db.execute(statement)

        return result.scalars().all()
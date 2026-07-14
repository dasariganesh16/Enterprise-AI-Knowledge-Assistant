from fastapi import (
    APIRouter,
    Depends,
    File,
    UploadFile,
)

from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.dependencies.auth import get_current_user
from app.dependencies.services import get_indexing_service
from app.models.user import User
from app.schemas.document import (
    DocumentListResponse,
    DocumentResponse,
)
from app.services.document_service import DocumentService
from app.services.indexing_service import IndexingService

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


@router.post(
    "/upload",
    response_model=DocumentResponse,
)
def upload_document(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    indexing_service: IndexingService = Depends(
        get_indexing_service,
    ),
):
    document = DocumentService.create(
        db=db,
        file=file,
        user=current_user,
    )

    indexing_service.index_document(
    document,
    )

    return DocumentResponse(
        id=document.id,
        filename=document.filename,
        message="Document uploaded successfully",
    )


@router.get(
    "",
    response_model=list[DocumentListResponse],
)
def get_documents(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return DocumentService.get_all(
        db=db,
        user=current_user,
    )
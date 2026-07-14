from fastapi import APIRouter, Depends

from app.dependencies.services import get_retrieval_service
from app.schemas.search import SearchRequest, SearchResponse
from app.services.retrieval_service import RetrievalService

router = APIRouter(
    prefix="/search",
    tags=["Search"],
)


@router.post(
    "",
    response_model=list[SearchResponse],
)
def search(
    request: SearchRequest,
    retrieval_service: RetrievalService = Depends(
        get_retrieval_service,
    ),
):

    results = retrieval_service.retrieve(
        question=request.question,
        top_k=request.top_k,
    )

    return [
        SearchResponse(
            score=result.score,
            text=result.chunk.chunk.text,
        )
        for result in results
    ]
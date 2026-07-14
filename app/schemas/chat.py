from pydantic import BaseModel


class ChatRequest(BaseModel):
    question: str
    question: str


class SourceResponse(BaseModel):
    chunk_index: int
    score: float
    text: str


class ChatResponse(BaseModel):
    answer: str
    sources: list[SourceResponse]
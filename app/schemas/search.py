from pydantic import BaseModel



class SearchRequest(BaseModel):
    question: str
    top_k: int = 5
    


class SearchResponse(BaseModel):
    score: float
    text: str
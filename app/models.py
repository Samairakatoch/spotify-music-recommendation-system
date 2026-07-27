from pydantic import BaseModel
from typing import List


class Recommendation(BaseModel):
    song: str
    artist: str
    album: str
    genre: str
    popularity: int
    similarity_score: float


class RecommendationResponse(BaseModel):
    input_song: str
    recommendations: List[Recommendation]
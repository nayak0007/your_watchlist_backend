from typing import List, Optional
from pydantic import BaseModel

class MediaItem(BaseModel):
    id: str
    title: str
    overview: str
    media_type: str  # "movie" or "tv"
    release_date: Optional[str] = None
    rating: Optional[float] = 0.0
    poster_path: Optional[str] = None
    backdrop_path: Optional[str] = None
    providers: List[str] = []
    cast: List[str] = []
    director: Optional[str] = None
    genres: List[str] = []

class ProviderInfo(BaseModel):
    name: str
    logo_url: Optional[str] = None

class SearchQuery(BaseModel):
    query: str

class RecommendQuery(BaseModel):
    prompt: str
    limit: Optional[int] = 10

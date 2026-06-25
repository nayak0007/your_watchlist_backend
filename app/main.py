from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from app.config import settings
from app.models import MediaItem, ProviderInfo, RecommendQuery
from app.services.tmdb import get_trending_media, search_media
from app.services.gemini import get_recommendations

app = FastAPI(
    title="YourWatchlist API Backend",
    description="Python backend aggregating trending OTT media in India and serving AI-powered recommendations.",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Popular OTT providers list for India
POPULAR_PROVIDERS = [
    ProviderInfo(name="Netflix", logo_url="https://www.themoviedb.org/assets/2/v4/logos/v2/blue_square_2-d53b4d5576390256d85f26c3b0e393112b0ddae4e28096f18390cd9d085B.svg"),
    ProviderInfo(name="Amazon Prime Video", logo_url="https://www.themoviedb.org/assets/2/v4/logos/v2/blue_square_2-d53b4d5576390256d85f26c3b0e393112b0ddae4e28096f18390cd9d085B.svg"),
    ProviderInfo(name="Disney+ Hotstar", logo_url="https://www.themoviedb.org/assets/2/v4/logos/v2/blue_square_2-d53b4d5576390256d85f26c3b0e393112b0ddae4e28096f18390cd9d085B.svg"),
    ProviderInfo(name="JioCinema", logo_url="https://www.themoviedb.org/assets/2/v4/logos/v2/blue_square_2-d53b4d5576390256d85f26c3b0e393112b0ddae4e28096f18390cd9d085B.svg"),
    ProviderInfo(name="Zee5", logo_url="https://www.themoviedb.org/assets/2/v4/logos/v2/blue_square_2-d53b4d5576390256d85f26c3b0e393112b0ddae4e28096f18390cd9d085B.svg"),
    ProviderInfo(name="SonyLIV", logo_url="https://www.themoviedb.org/assets/2/v4/logos/v2/blue_square_2-d53b4d5576390256d85f26c3b0e393112b0ddae4e28096f18390cd9d085B.svg")
]

@app.get("/")
def read_root():
    return {
        "status": "online",
        "mode": "Mock" if settings.USE_MOCK_DATA else "Live (TMDB + Gemini)",
        "message": "Welcome to the YourWatchlist API Backend!"
    }

@app.get("/trending", response_model=List[MediaItem])
def get_trending(provider: Optional[str] = Query(None, description="Filter trending by OTT provider name")):
    """Get trending movies and TV shows in India, optionally filtered by provider."""
    return get_trending_media(provider)

@app.get("/search", response_model=List[MediaItem])
def search(query: str = Query(..., description="Search query for title, cast, director, etc.")):
    """Search for movies and TV shows by keyword, cast, or director."""
    if not query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    return search_media(query)

@app.post("/recommend", response_model=List[MediaItem])
def recommend(body: RecommendQuery):
    """AI recommendations endpoint based on natural language queries."""
    if not body.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty")
    return get_recommendations(body.prompt)

@app.get("/providers", response_model=List[ProviderInfo])
def get_providers():
    """Retrieve the list of supported Indian OTT providers."""
    return POPULAR_PROVIDERS

@app.post("/toggle-mock")
def toggle_mock(use_mock: bool):
    """Dynamically toggle the mock data switch."""
    settings.USE_MOCK_DATA = use_mock
    mode = "Mock" if use_mock else "Live"
    return {
        "message": f"Successfully toggled backend to {mode} mode.",
        "use_mock": settings.USE_MOCK_DATA
    }

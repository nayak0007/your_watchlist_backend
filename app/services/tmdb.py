import requests
from typing import List, Optional
from app.config import settings
from app.models import MediaItem
from app.services.mock_data import get_mock_trending, search_mock_medias

TMDB_BASE_URL = "https://api.themoviedb.org/3"

# TMDB Provider IDs in India (watch_region=IN)
PROVIDER_MAPPING = {
    "netflix": 8,
    "amazon prime video": 119,
    "disney+ hotstar": 122,
    "jiocinema": 220,
    "zee5": 232,
    "sonyliv": 237
}

PROVIDER_REVERSE_MAPPING = {v: k.title() for k, v in PROVIDER_MAPPING.items()}

def get_headers():
    return {
        "accept": "application/json",
        "Authorization": f"Bearer {settings.TMDB_API_KEY}" if settings.TMDB_API_KEY.startswith("eyJ") else ""
    }

def get_params():
    params = {}
    if not settings.TMDB_API_KEY.startswith("eyJ"):
        params["api_key"] = settings.TMDB_API_KEY
    return params

def fetch_media_details(media_id: int, media_type: str) -> Optional[MediaItem]:
    """Fetch additional details like cast, director, and watch providers for a TMDB media item."""
    try:
        params = get_params()
        headers = get_headers()
        
        # 1. Fetch details (to get genres, etc.)
        details_url = f"{TMDB_BASE_URL}/{media_type}/{media_id}"
        details_res = requests.get(details_url, headers=headers, params=params, timeout=5)
        if details_res.status_code != 200:
            return None
        details = details_res.json()

        # 2. Fetch credits (cast & crew)
        credits_url = f"{TMDB_BASE_URL}/{media_type}/{media_id}/credits"
        credits_res = requests.get(credits_url, headers=headers, params=params, timeout=5)
        cast_names = []
        director_name = None
        if credits_res.status_code == 200:
            credits_data = credits_res.json()
            cast_names = [member["name"] for member in credits_data.get("cast", [])[:5]]
            
            # Find director
            for crew_member in credits_data.get("crew", []):
                if crew_member.get("job") == "Director":
                    director_name = crew_member.get("name")
                    break

        # 3. Fetch watch providers for India (IN)
        providers_url = f"{TMDB_BASE_URL}/{media_type}/{media_id}/watch/providers"
        providers_res = requests.get(providers_url, headers=headers, params=params, timeout=5)
        providers_list = []
        if providers_res.status_code == 200:
            providers_data = providers_res.json()
            results = providers_data.get("results", {})
            india_providers = results.get("IN", {})
            flatrate = india_providers.get("flatrate", [])
            for provider in flatrate:
                p_name = provider.get("provider_name")
                if p_name:
                    providers_list.append(p_name)

        title = details.get("title") or details.get("name") or "Unknown Title"
        release_date = details.get("release_date") or details.get("first_air_date") or ""
        
        return MediaItem(
            id=f"{media_type}_{media_id}",
            title=title,
            overview=details.get("overview", ""),
            media_type=media_type,
            release_date=release_date,
            rating=details.get("vote_average", 0.0),
            poster_path=f"https://image.tmdb.org/t/p/w500{details.get('poster_path')}" if details.get("poster_path") else None,
            backdrop_path=f"https://image.tmdb.org/t/p/w1280{details.get('backdrop_path')}" if details.get("backdrop_path") else None,
            providers=providers_list,
            cast=cast_names,
            director=director_name,
            genres=[g["name"] for g in details.get("genres", [])]
        )
    except Exception as e:
        print(f"Error fetching media details: {e}")
        return None

def get_trending_media(provider: Optional[str] = None) -> List[MediaItem]:
    """Fetch popular media in India, optionally filtered by provider."""
    if settings.USE_MOCK_DATA or not settings.TMDB_API_KEY:
        return get_mock_trending(provider)

    try:
        headers = get_headers()
        
        # Get movies
        movie_url = f"{TMDB_BASE_URL}/discover/movie"
        movie_params = get_params()
        movie_params.update({
            "watch_region": "IN",
            "sort_by": "popularity.desc",
            "language": "en-US"
        })
        if provider:
            p_id = PROVIDER_MAPPING.get(provider.lower())
            if p_id:
                movie_params["with_watch_providers"] = str(p_id)
        
        movie_res = requests.get(movie_url, headers=headers, params=movie_params, timeout=8)
        
        # Get TV Shows
        tv_url = f"{TMDB_BASE_URL}/discover/tv"
        tv_params = get_params()
        tv_params.update({
            "watch_region": "IN",
            "sort_by": "popularity.desc",
            "language": "en-US"
        })
        if provider:
            p_id = PROVIDER_MAPPING.get(provider.lower())
            if p_id:
                tv_params["with_watch_providers"] = str(p_id)
                
        tv_res = requests.get(tv_url, headers=headers, params=tv_params, timeout=8)

        medias = []
        
        # Process Movies
        if movie_res.status_code == 200:
            movie_results = movie_res.json().get("results", [])[:10]
            for item in movie_results:
                detailed_item = fetch_media_details(item["id"], "movie")
                if detailed_item:
                    medias.append(detailed_item)

        # Process TV Shows
        if tv_res.status_code == 200:
            tv_results = tv_res.json().get("results", [])[:10]
            for item in tv_results:
                detailed_item = fetch_media_details(item["id"], "tv")
                if detailed_item:
                    medias.append(detailed_item)

        # Sort by rating or release date/popularity
        medias.sort(key=lambda x: x.rating or 0.0, reverse=True)
        return medias
    except Exception as e:
        print(f"Error fetching live trending media: {e}. Falling back to mock data.")
        return get_mock_trending(provider)

def search_media(query: str) -> List[MediaItem]:
    """Search TMDB for movies/tv shows by title, cast, crew."""
    if settings.USE_MOCK_DATA or not settings.TMDB_API_KEY:
        return search_mock_medias(query)

    try:
        headers = get_headers()
        params = get_params()
        params.update({
            "query": query,
            "language": "en-US",
            "page": 1
        })
        
        # We use multi-search to find movies, tv shows, or people
        search_url = f"{TMDB_BASE_URL}/search/multi"
        res = requests.get(search_url, headers=headers, params=params, timeout=8)
        
        if res.status_code != 200:
            return search_mock_medias(query)
            
        results = res.json().get("results", [])
        medias = []
        
        for item in results[:15]:
            media_type = item.get("media_type")
            if media_type in ["movie", "tv"]:
                detailed = fetch_media_details(item["id"], media_type)
                if detailed:
                    medias.append(detailed)
            elif media_type == "person":
                # For person, retrieve their movie/tv credits
                known_for = item.get("known_for", [])
                for k_item in known_for[:3]:
                    k_type = k_item.get("media_type")
                    if k_type in ["movie", "tv"]:
                        detailed = fetch_media_details(k_item["id"], k_type)
                        if detailed:
                            medias.append(detailed)
                            
        return medias
    except Exception as e:
        print(f"Error in live search: {e}. Falling back to mock search.")
        return search_mock_medias(query)

import json
import traceback
from typing import List
import google.generativeai as genai
from app.config import settings
from app.models import MediaItem
from app.services.mock_data import MOCK_MEDIAS, search_mock_medias
from app.services.tmdb import search_media

def get_recommendations(prompt: str) -> List[MediaItem]:
    """Get recommendations using Gemini AI if live, or rule-based mock logic if mock."""
    if settings.USE_MOCK_DATA or not settings.GEMINI_API_KEY:
        return get_mock_recommendations(prompt)

    try:
        # Initialize Gemini API
        genai.configure(api_key=settings.GEMINI_API_KEY)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        system_instruction = (
            "You are a helpful cinematic assistant for the 'YourWatchlist' app in India.\n"
            "Analyze the user's prompt and recommend exactly 5-8 movies or web series available in India.\n"
            "Return the recommendations ONLY as a raw JSON array of strings containing the movie/series titles.\n"
            "Example format: [\"Mirzapur\", \"Scam 1992: The Harshad Mehta Story\", \"Kalki 2898 AD\"]\n"
            "Do not include markdown tags, code block wrappers (like ```json), or explanatory text. Just the raw JSON list."
        )
        
        response = model.generate_content(
            f"{system_instruction}\n\nUser Prompt: {prompt}"
        )
        
        text = response.text.strip()
        # Clean up any potential markdown code blocks if the model ignored instructions
        if text.startswith("```"):
            lines = text.split("\n")
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines[-1].startswith("```"):
                lines = lines[:-1]
            text = "\n".join(lines).strip()
            
        titles = json.loads(text)
        
        recommended_medias = []
        seen_titles = set()
        
        for title in titles:
            if not isinstance(title, str) or title.lower() in seen_titles:
                continue
            seen_titles.add(title.lower())
            
            # Look up this title via TMDB API
            search_results = search_media(title)
            if search_results:
                # Add the closest matching result
                recommended_medias.append(search_results[0])
                
        return recommended_medias
    except Exception as e:
        print(f"Error in Gemini recommendations: {e}")
        traceback.print_exc()
        return get_mock_recommendations(prompt)

def get_mock_recommendations(prompt: str) -> List[MediaItem]:
    """Fallback rule-based recommendation based on mock data keywords."""
    p = prompt.lower()
    
    # 1. Check for specific genre keywords
    matching_items = []
    
    # Simple keyword mapping
    keywords = {
        "action": "Action",
        "comedy": "Comedy",
        "crime": "Crime",
        "drama": "Drama",
        "thriller": "Thriller",
        "sci-fi": "Sci-Fi",
        "science fiction": "Sci-Fi",
        "family": "Family",
        "horror": "Horror",
        "mystery": "Mystery",
        "biography": "Biography",
        "adventure": "Adventure"
    }
    
    matched_genres = [genre for key, genre in keywords.items() if key in p]
    
    # Also look for actor/director names in prompt
    actors_directors = ["pankaj", "tripathi", "ali", "fazal", "jitendra", "manoj", "bajpayee", "shah rukh", "deepika", "prabhas", "fahadh", "faasil", "mammootty", "anurag", "kashyap", "vijay", "sethupathi"]
    matched_names = [name for name in actors_directors if name in p]

    # Search for items matching genres or names
    for m in MOCK_MEDIAS:
        score = 0
        if any(g in m.genres for g in matched_genres):
            score += 2
        if m.director and any(n in m.director.lower() for n in matched_names):
            score += 3
        if any(any(n in c.lower() for n in matched_names) for c in m.cast):
            score += 3
        
        # Match description/title keywords
        for keyword in p.split():
            if len(keyword) > 3:
                if keyword in m.title.lower():
                    score += 5
                if keyword in m.overview.lower():
                    score += 1
                    
        if score > 0:
            matching_items.append((score, m))
            
    # Sort by score
    matching_items.sort(key=lambda x: x[0], reverse=True)
    
    results = [item for _, item in matching_items[:6]]
    
    # If no matches, return a subset of popular movies/shows
    if not results:
        results = MOCK_MEDIAS[:5]
        
    return results

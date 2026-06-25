from typing import List
from app.models import MediaItem

MOCK_MEDIAS: List[MediaItem] = [
    MediaItem(
        id="m1",
        title="Mirzapur",
        overview="A shocking incident at a wedding procession ignites a series of events, entangling the lives of two families in the lawless city of Mirzapur.",
        media_type="tv",
        release_date="2018-11-16",
        rating=8.5,
        poster_path="https://image.tmdb.org/t/p/w500/nmN94TrmM0z7g3lY0K7G4W31t1p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/q3j13dC2H1615WpUp1D3tFwN87Q.jpg",
        providers=["Amazon Prime Video"],
        cast=["Pankaj Tripathi", "Ali Fazal", "Divyenndu", "Shweta Tripathi"],
        director="Gurmmeet Singh",
        genres=["Action", "Crime", "Drama"]
    ),
    MediaItem(
        id="m2",
        title="Panchayat",
        overview="Abhishek, an engineering graduate, takes up a job as secretary of a Panchayat office in a remote village in Uttar Pradesh due to lack of better job options.",
        media_type="tv",
        release_date="2020-04-03",
        rating=8.9,
        poster_path="https://image.tmdb.org/t/p/w500/n5R4yWdG49P7PZgW3Tz6qg98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/e7wT9sC5qV0xK0xW6c3l89WcTzG.jpg",
        providers=["Amazon Prime Video"],
        cast=["Jitendra Kumar", "Raghubir Yadav", "Neena Gupta", "Faisal Malik"],
        director="Deepak Kumar Mishra",
        genres=["Comedy", "Drama"]
    ),
    MediaItem(
        id="m3",
        title="The Family Man",
        overview="Srikant Tiwari is a middle-class man who also serves as a world-class spy in the Threat Analysis and Surveillance Cell (TASC), a branch of the National Investigation Agency.",
        media_type="tv",
        release_date="2019-09-20",
        rating=8.7,
        poster_path="https://image.tmdb.org/t/p/w500/2s8K1F8Z6t9T0xW6c3l89WcTzG.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/q8k3C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["Amazon Prime Video"],
        cast=["Manoj Bajpayee", "Sharib Hashmi", "Priyamani", "Samantha Ruth Prabhu"],
        director="Raj & DK",
        genres=["Action", "Comedy", "Drama", "Thriller"]
    ),
    MediaItem(
        id="m4",
        title="Sacred Games",
        overview="A link in their pasts leads an honest cop to a fugitive gang boss whose cryptic warning spurs the officer on a quest to save Mumbai from cataclysm.",
        media_type="tv",
        release_date="2018-07-06",
        rating=8.6,
        poster_path="https://image.tmdb.org/t/p/w500/3o9Zq1z6W4xZ6HlWdG5X7f98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/e8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["Netflix"],
        cast=["Saif Ali Khan", "Nawazuddin Siddiqui", "Radhika Apte", "Pankaj Tripathi"],
        director="Anurag Kashyap",
        genres=["Action", "Crime", "Drama"]
    ),
    MediaItem(
        id="m5",
        title="Delhi Crime",
        overview="Based on the 2012 Nirbhaya case, Delhi Crime follows the Delhi Police investigation into the finding of the men who perpetrated the crime.",
        media_type="tv",
        release_date="2019-03-22",
        rating=8.5,
        poster_path="https://image.tmdb.org/t/p/w500/o7g3Z1z6W4xZ6HlWdG5X7f98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/r8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["Netflix"],
        cast=["Shefali Shah", "Rasika Dugal", "Rajesh Tailang", "Adil Hussain"],
        director="Richie Mehta",
        genres=["Crime", "Drama"]
    ),
    MediaItem(
        id="m6",
        title="Asur: Welcome to Your Dark Side",
        overview="A unique mythological thriller that pits two opposing worlds against each other: the close-to-science world of forensic science and the deep mysticism of Indian mythology.",
        media_type="tv",
        release_date="2020-03-02",
        rating=8.4,
        poster_path="https://image.tmdb.org/t/p/w500/y4W3Tz6qg98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/u8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["JioCinema"],
        cast=["Arshad Warsi", "Barun Sobti", "Anupriya Goenka", "Ridhi Dogra"],
        director="Oni Sen",
        genres=["Crime", "Mystery", "Thriller"]
    ),
    MediaItem(
        id="m7",
        title="Scam 1992: The Harshad Mehta Story",
        overview="Set in 1980's & 90's Bombay, Scam 1992 follows the life of Harshad Mehta, a stockbroker who took the stock market to dizzying heights & his catastrophic downfall.",
        media_type="tv",
        release_date="2020-10-09",
        rating=9.3,
        poster_path="https://image.tmdb.org/t/p/w500/4PZgW3Tz6qg98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/i8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["SonyLIV"],
        cast=["Pratik Gandhi", "Shreya Dhanwanthary", "Hemant Kher", "Anjali Barot"],
        director="Hansal Mehta",
        genres=["Crime", "Drama", "Biography"]
    ),
    MediaItem(
        id="m8",
        title="Kalki 2898 AD",
        overview="A modern avatar of Vishnu, a Hindu god, is believed to have descended to earth to protect the world from evil forces in a futuristic setting.",
        media_type="movie",
        release_date="2024-06-27",
        rating=7.8,
        poster_path="https://image.tmdb.org/t/p/w500/d7QoP4Xz6W4xZ6HlWdG5X7f98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/o8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["Netflix", "Amazon Prime Video"],
        cast=["Prabhas", "Amitabh Bachchan", "Kamal Haasan", "Deepika Padukone"],
        director="Nag Ashwin",
        genres=["Action", "Sci-Fi", "Drama"]
    ),
    MediaItem(
        id="m9",
        title="Jawan",
        overview="A commercial action entertainer, where a man is driven by a personal vendetta to rectify the wrongs in society, while keeping a promise made years ago.",
        media_type="movie",
        release_date="2023-09-07",
        rating=7.5,
        poster_path="https://image.tmdb.org/t/p/w500/x5R4yWdG49P7PZgW3Tz6qg98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/p8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["Netflix"],
        cast=["Shah Rukh Khan", "Nayanthara", "Vijay Sethupathi", "Deepika Padukone"],
        director="Atlee",
        genres=["Action", "Thriller"]
    ),
    MediaItem(
        id="m10",
        title="12th Fail",
        overview="The real-life story of IPS Officer Manoj Kumar Sharma and IRS Officer Shraddha Joshi, and their struggles to clear the UPSC civil service exams.",
        media_type="movie",
        release_date="2023-10-27",
        rating=9.0,
        poster_path="https://image.tmdb.org/t/p/w500/z5R4yWdG49P7PZgW3Tz6qg98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/w8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["Disney+ Hotstar"],
        cast=["Vikrant Massey", "Medha Shankar", "Anant V Joshi", "Anshumaan Pushkar"],
        director="Vidhu Vinod Chopra",
        genres=["Drama", "Biography"]
    ),
    MediaItem(
        id="m11",
        title="Manjummel Boys",
        overview="A group of friends from a small town in Kerala go on a trip to Kodaikanal, but things take a tragic turn when one of them falls into the Guna Caves.",
        media_type="movie",
        release_date="2024-02-22",
        rating=8.4,
        poster_path="https://image.tmdb.org/t/p/w500/v5R4yWdG49P7PZgW3Tz6qg98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/a8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["Disney+ Hotstar"],
        cast=["Soubin Shahir", "Sreenath Bhasi", "Balu Varghese", "Ganapathi"],
        director="Chidambaram",
        genres=["Adventure", "Thriller", "Drama"]
    ),
    MediaItem(
        id="m12",
        title="Aavesham",
        overview="Three college students move to Bangalore to complete their degree but get involved in a feud with local seniors. They seek help from a local gangster named Ranga.",
        media_type="movie",
        release_date="2024-04-11",
        rating=8.2,
        poster_path="https://image.tmdb.org/t/p/w500/k5R4yWdG49P7PZgW3Tz6qg98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/b8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["Amazon Prime Video"],
        cast=["Fahadh Faasil", "Sajin Gopu", "Hipzster", "Mithun Jai Shankar"],
        director="Jithu Madhavan",
        genres=["Action", "Comedy"]
    ),
    MediaItem(
        id="m13",
        title="Maharaja",
        overview="A quiet barber seeks vengeance after a home invasion leaves his daughter injured and their beloved dustbin 'Lakshmi' missing.",
        media_type="movie",
        release_date="2024-06-14",
        rating=8.6,
        poster_path="https://image.tmdb.org/t/p/w500/l5R4yWdG49P7PZgW3Tz6qg98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/c8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["Netflix"],
        cast=["Vijay Sethupathi", "Anurag Kashyap", "Mamta Mohandas", "Natty"],
        director="Nithilan Saminathan",
        genres=["Action", "Drama", "Thriller"]
    ),
    MediaItem(
        id="m14",
        title="Gullak",
        overview="Set in a quaint town in North India, Gullak is a beautiful collection of quirky and relatable stories of the Mishra family.",
        media_type="tv",
        release_date="2019-06-27",
        rating=9.1,
        poster_path="https://image.tmdb.org/t/p/w500/q5R4yWdG49P7PZgW3Tz6qg98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/d8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["SonyLIV"],
        cast=["Jameel Khan", "Geetanjali Kulkarni", "Vaibhav Raj Gupta", "Harsh Mayar"],
        director="Amrit Raj Gupta",
        genres=["Comedy", "Drama", "Family"]
    ),
    MediaItem(
        id="m15",
        title="Bramayugam",
        overview="A runaway court singer, escaping slavery, stumbles upon a mysterious, dilapidated mansion ruled by an enigmatic and powerful old man.",
        media_type="movie",
        release_date="2024-02-15",
        rating=8.1,
        poster_path="https://image.tmdb.org/t/p/w500/r5R4yWdG49P7PZgW3Tz6qg98m3p.jpg",
        backdrop_path="https://image.tmdb.org/t/p/w1280/s8C2H1615WpUp1D3tFwN87Q.jpg",
        providers=["SonyLIV"],
        cast=["Mammootty", "Arjun Ashokan", "Sidharth Bharathan", "Amalda Liz"],
        director="Rahul Sadasivan",
        genres=["Horror", "Mystery", "Thriller"]
    )
]

def get_mock_trending(provider: str = None) -> List[MediaItem]:
    if not provider:
        return MOCK_MEDIAS
    return [m for m in MOCK_MEDIAS if provider.lower() in [p.lower() for p in m.providers]]

def search_mock_medias(query: str) -> List[MediaItem]:
    q = query.lower()
    results = []
    for m in MOCK_MEDIAS:
        # Match title
        if q in m.title.lower():
            results.append(m)
            continue
        # Match overview
        if q in m.overview.lower():
            results.append(m)
            continue
        # Match director
        if m.director and q in m.director.lower():
            results.append(m)
            continue
        # Match cast members
        if any(q in c.lower() for c in m.cast):
            results.append(m)
            continue
        # Match genres
        if any(q in g.lower() for g in m.genres):
            results.append(m)
            continue
    return results

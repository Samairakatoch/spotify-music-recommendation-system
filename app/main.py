from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.recommender import recommend_songs
from app.utils import search_song
from app.logger import logger

app = FastAPI(
    title="Spotify Recommendation API",
    description="Machine Learning based Spotify Music Recommendation System",
    version="1.0.0"
)

# ---------------- CORS ---------------- #

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------- #

@app.get("/")
def home():

    logger.info("Home endpoint accessed")

    return {
        "message": "Welcome to Spotify Recommendation API",
        "status": "Running"
    }


@app.get("/health")
def health():

    logger.info("Health endpoint accessed")

    return {
        "status": "Healthy"
    }


@app.get("/recommend")
def recommend(song: str):

    logger.info(f"Recommendation requested for: {song}")

    try:

        result = recommend_songs(song)

        logger.info("Recommendation generated successfully")

        return result

    except Exception as e:

        logger.error(str(e))

        return {
            "status": "Error",
            "message": str(e)
        }


@app.get("/search")
def search(song: str):

    logger.info(f"Search requested for: {song}")

    try:

        result = search_song(song)

        logger.info("Search completed successfully")

        return result

    except Exception as e:

        logger.error(str(e))

        return {
            "status": "Error",
            "message": str(e)
        }
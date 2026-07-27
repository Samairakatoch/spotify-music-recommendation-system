import pandas as pd
from rapidfuzz import process
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ==========================
# Load Dataset
# ==========================
df = pd.read_csv("data/spotify_cleaned.csv")
df = df.fillna("")

# ==========================
# Combined Features
# ==========================
df["combined_features"] = (
    df["name"].astype(str) + " " +
    df["artists"].astype(str) + " " +
    df["genre"].astype(str) + " " +
    df["album"].astype(str)
)

# ==========================
# TF-IDF
# ==========================
vectorizer = TfidfVectorizer(stop_words="english")

tfidf_matrix = vectorizer.fit_transform(df["combined_features"])

similarity_matrix = cosine_similarity(tfidf_matrix)

# List of all songs
song_list = df["name"].tolist()


def recommend_songs(song_name, num_recommendations=5):

    song_name = song_name.strip()

    # -------------------------
    # Exact Match
    # -------------------------
    matches = df[
        df["name"].str.lower() == song_name.lower()
    ]

    # -------------------------
    # Fuzzy Search
    # -------------------------
    if matches.empty:

        best_match = process.extractOne(
            song_name,
            song_list,
            score_cutoff=70
        )

        if best_match:

            corrected_song = best_match[0]

            matches = df[df["name"] == corrected_song]

        else:

            return {
                "status": "Not Found",
                "message": "Song not found in dataset.",
                "recommendations": []
            }

    song_index = matches.index[0]

    similarity_scores = list(enumerate(similarity_matrix[song_index]))

    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )[1:num_recommendations + 1]

    recommendations = []

    for idx, score in similarity_scores:

        recommendations.append({
            "song": df.iloc[idx]["name"],
            "artist": df.iloc[idx]["artists"],
            "album": df.iloc[idx]["album"],
            "genre": df.iloc[idx]["genre"],
            "popularity": int(df.iloc[idx]["popularity"]),
            "similarity_score": round(float(score), 3)
        })

    return {
        "status": "Success",
        "input_song": matches.iloc[0]["name"],
        "total_recommendations": len(recommendations),
        "recommendations": recommendations
    }
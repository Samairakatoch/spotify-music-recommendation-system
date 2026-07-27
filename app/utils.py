import pandas as pd

# Load dataset
df = pd.read_csv("data/spotify_cleaned.csv")

# Fill missing values
df = df.fillna("")


def search_song(song_name, limit=10):
    """
    Search songs by partial name.
    """

    song_name = song_name.lower().strip()

    results = df[
        df["name"]
        .astype(str)
        .str.lower()
        .str.contains(song_name, na=False)
    ]

    if results.empty:
        return {
            "message": "No songs found.",
            "results": []
        }

    songs = []

    for _, row in results.head(limit).iterrows():
        songs.append({
            "song": row["name"],
            "artist": row["artists"],
            "album": row["album"]
        })

    return {
        "total_results": len(songs),
        "results": songs
    }
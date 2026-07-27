from app.recommender import recommend_songs

song = input("Enter song name: ")

result = recommend_songs(song)

print(result)
# Ingestion Process

## Purpose
Loads songs from a Spotify playlist, generates descriptions, and stores them in ChromaDB with vector embeddings.

## Main Steps
1. **Get Playlist ID**: User provides a Spotify playlist ID.
2. **Fetch Songs**: Uses Spotify API to retrieve song details.
3. **Generate Descriptions**: Uses Gemini to create a setting description for each song.
4. **Store in ChromaDB**: Song data and description are stored with vector embeddings.

## Key Functions
- `get_spotify_auth_token()`
- `get_tracks_from_spotify(playlist_id)`
- `get_song_description_gemini(song_name, artist_name)`
- `load_tracks_to_chromadb(new_playlist_id)`

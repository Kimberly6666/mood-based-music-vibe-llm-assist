# Query & Recommendation Process

## Purpose
Recommends songs based on user-uploaded images or text, matching the vibe using vector similarity search.

## Main Steps
1. **User Input**: Upload image or enter text.
2. **Generate Setting Description**: Gemini creates a description of the vibe.
3. **Query ChromaDB**: Finds top 5 songs with similar descriptions.
4. **Display Results**: Shows recommended songs and links to Spotify.

## Key Functions
- `get_setting_description_from_image_gemini(photo_input)`
- `find_songs_chromadb(setting_description)`
- `handle_submit()`

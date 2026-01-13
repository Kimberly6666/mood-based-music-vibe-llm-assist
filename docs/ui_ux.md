# UI/UX Walkthrough

## Navigation
- Main app (`streamlit_app.py`) uses Streamlit's navigation to switch between:
  - Ingest Page (`pages/ingest.py`): Connect to playlist, load songs.
  - Query Page (`pages/query.py`): Upload image/text, get recommendations.

## Ingest Page
- Enter Spotify playlist ID
- Load songs to ChromaDB
- Clear playlist or remove songs
- View current playlist ID and open in Spotify

## Query Page
- Upload photo (camera or file)
- Enter text description
- Submit to get recommendations
- View uploaded image, prompt sent to Gemini, and top recommended songs

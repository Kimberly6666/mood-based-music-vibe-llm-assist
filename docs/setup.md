# Setup & Configuration

## Prerequisites
- ChromaDB installed
- Gemini API access
- Spotify account with playlist

## Installation
```bash
pip install -r requirements.txt
pip install chromadb google-generativeai
```

## Configuration
1. Create a `secrets.toml` and fill in your credentials:
   - CHROMADB_PATH (local or remote)
   - GEMINI_API_KEY
   - SPOTIFY_CLIENT_ID
   - SPOTIFY_CLIENT_SECRET

2. Run the app:
```bash
streamlit run streamlit_app.py
```

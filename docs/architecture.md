# Architecture & Data Flow

-
```mermaid
flowchart TD
	A[User] -->|Image/Text| B(Streamlit UI)
	B -->|Playlist ID| C[Spotify API]
	B -->|Query| D[Gemini LLM]
	C -->|Song Data| E[ChromaDB]
	D -->|Descriptions/Embeddings| E
	E -->|Recommendations| B
```

## Components
- **Streamlit App**: Main UI, navigation between ingestion and query pages.
- **ChromaDB**: Stores song metadata and vector embeddings.
- **Gemini**: Generates song and setting descriptions, provides embeddings.
- **Spotify API**: Fetches playlist and song data.

## Data Flow
1. **Ingestion**: Fetch playlist from Spotify → Generate descriptions via Gemini → Store in ChromaDB.
2. **Query**: User uploads image/text → Generate setting description via Gemini → Query ChromaDB for similar songs → Display results.

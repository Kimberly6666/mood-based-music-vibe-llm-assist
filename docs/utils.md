# Utilities & Connections

## Purpose
Handles connections to ChromaDB and Gemini, manages session state for collections and clients.

## Main Functions
- `intialize_connections()`: Initializes ChromaDB and Gemini clients in session state.
- `get_chromadb_collection(collection_name)`: Connects to ChromaDB collection.
- `load_gemini_client()`: Loads Gemini client.

## Usage
These utilities are imported and used in both ingestion and query pages to ensure connections are available and cached.

# Vibe Check Project Overview

Vibe Check is a multimodal music search application that recommends songs based on the user's current vibe, using images and text. It integrates ChromaDB (vector database), Gemini (LLM), and Spotify API for vector similarity search and Retrieval Augmented Generation (RAG).

## Key Features
- Upload images or text to get curated song recommendations.
- Uses Gemini to generate setting descriptions for songs and user inputs.
- Stores song data and embeddings in ChromaDB for fast similarity search.
- Interactive Streamlit UI for ingestion and querying.

## Main Technologies
- Streamlit (UI)
- ChromaDB (Vector DB)
- Gemini (LLM & Embeddings)
- Spotify API (Music Data)


import streamlit as st
import chromadb
import google.generativeai as genai

def intialize_connections():
    if "chromadb_client" not in st.session_state:
        st.session_state["chromadb_client"] = chromadb.PersistentClient(path=st.secrets["CHROMADB_PATH"])
    if "song_collection" not in st.session_state:
        st.session_state["song_collection"] = get_chromadb_collection("songs")
    if "pid_collection" not in st.session_state:
        st.session_state["pid_collection"] = get_chromadb_collection("playlist_ids")
    if "gemini_client" not in st.session_state:
        st.session_state["gemini_client"] = load_gemini_client()

@st.cache_resource
def get_chromadb_collection(collection_name):
    client = st.session_state["chromadb_client"]
    try:
        collection = client.get_collection(collection_name)
    except Exception:
        # If not found, create it
        collection = client.create_collection(collection_name)
    print("collection:", collection)
    return collection

@st.cache_resource
def load_gemini_client():
    genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
    return genai

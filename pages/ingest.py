import streamlit as st
from utils.connect import intialize_connections
import requests
import time


intialize_connections()

st.markdown("""
<style>
.section-header {
    font-size: 1.8em;
    font-weight: 700;
    background: linear-gradient(90deg, #ff006e, #8338ec);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 10px;
}
.section-desc {
    color: #666;
    font-size: 1em;
    margin-bottom: 20px;
}
</style>
<p class="section-header">🎧 Your Music Library</p>
<p class="section-desc">Load your Spotify playlists or create custom ones to discover music that matches your mood.</p>
""", unsafe_allow_html=True)

def get_current_pid():
    # ChromaDB: get all docs and return the first one's _id if exists
    results = st.session_state.pid_collection.get()
    if results and results.get('documents') and len(results['documents']) > 0:
        doc = results['documents'][0]
        return doc.get('_id') if isinstance(doc, dict) else doc
    else:
        return None

if "current_pid" not in st.session_state:
    st.session_state.current_pid = get_current_pid()

@st.cache_data
def get_spotify_auth_token():
    auth_url = 'https://accounts.spotify.com/api/token'
    auth_response = requests.post(auth_url, {
        'grant_type': 'client_credentials',
        'client_id': st.secrets["SPOTIFY_CLIENT_ID"],
        'client_secret': st.secrets["SPOTIFY_CLIENT_SECRET"],
    })
    auth_response_data = auth_response.json()
    access_token = auth_response_data['access_token']
    return access_token

@st.cache_data
def get_tracks_from_spotify(playlist_id):
    access_token = get_spotify_auth_token()
    headers = {
        'Authorization': f'Bearer {access_token}',
    }
    playlist_url = f'https://api.spotify.com/v1/playlists/{playlist_id}/tracks'
    try:
        response = requests.get(playlist_url, headers=headers)
        response.raise_for_status()
        playlist_tracks = response.json()['items']
        return playlist_tracks
    except requests.exceptions.RequestException:
        return None
    

@st.cache_data
def get_song_description_gemini(song_name, artist_name):
    prompt = f"You are an AI agent that helps users determine what songs to play to match their setting. Based on the included song name and artist, '{song_name}' by '{artist_name}', write up a description of what kind of setting would be appropriate to listen to. Do not make assumptions based purely on the song name, you should try to use real information about the song to come up with your setting description."
    model = st.session_state.gemini_client.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content(prompt)
    return response.text.strip()

def load_tracks_to_chromadb(new_playlist_id):
    playlist_tracks = get_tracks_from_spotify(new_playlist_id)
    print('playlist_tracks', playlist_tracks)
    if playlist_tracks:
        if new_playlist_id == st.session_state["current_pid"]:
            st.toast("Reloading songs from current playlist - checking for new songs.")
        else:
            clear_playlist()
            st.session_state.pid_collection.add([{"_id": new_playlist_id}])
        progress_bar = st.progress(0, "Loading tracks to ChromaDB...")
        num_tracks = len(playlist_tracks)
        for i in range(num_tracks):
            percentage_complete = i / float(num_tracks)
            st.session_state["current_loading_num"] = i / float(num_tracks)
            item = playlist_tracks[i]
            track = item['track']
            song = track["name"]
            artist = track['artists'][0]['name']
            song_url = track['external_urls']['spotify']
            print(f"Song Name: {song} | Artist Name: {artist} | Song URL: {song_url}")

            # ChromaDB doesn't have find_one, so we check by filtering
            existing = st.session_state.song_collection.get(where={"Song_URL": song_url})
            if existing:
                progress_text = f"Skipping song {i + 1} of {num_tracks}, already loaded: {song} - {artist}"
                progress_bar.progress(percentage_complete, progress_text)
                time.sleep(0.1)
            else:
                progress_text = f"Loading song {i + 1} of {num_tracks}: {song} - {artist}"
                progress_bar.progress(percentage_complete, progress_text)
                description = get_song_description_gemini(song, artist)
                print(description)
                doc = {
                    "Song_Name": song,
                    "Artist": artist,
                    "Song_URL": song_url,
                    "Description": description
                }
                st.session_state.song_collection.add([f"{song} {artist}"], documents=[description], metadatas=[doc])
        progress_bar.progress(1.0, f"Finished loading {i + 1} of {num_tracks} songs to ChromaDB.")
        time.sleep(2)
        progress_bar.empty()
        st.session_state.current_pid = new_playlist_id
    else:
        st.toast("Please submit a valid Spotify playlist ID.")

def clear_playlist():
    print("clear playlist called")
    # Get all IDs and delete them
    all_songs = st.session_state.song_collection.get()
    if all_songs['ids']:
        st.session_state.song_collection.delete(ids=all_songs['ids'])
    
    all_pids = st.session_state.pid_collection.get()
    if all_pids['ids']:
        st.session_state.pid_collection.delete(ids=all_pids['ids'])
    
    st.session_state.current_pid = None

def load_playlist():
    new_playlist_id = st.session_state["pid_input"]
    load_tracks_to_chromadb(new_playlist_id)

def remove_few_songs_from_chromadb():
    # Remove 2 random songs from ChromaDB
    results = st.session_state.song_collection.get()
    if results and results['ids'] and len(results['ids']) >= 2:
        ids_to_delete = results['ids'][:2]
        st.session_state.song_collection.delete(ids=ids_to_delete)
        st.toast(f"Removed {len(ids_to_delete)} songs from ChromaDB")
    else:
        st.toast("Not enough songs to remove")

@st.cache_data
def generate_custom_songs(artists_str, genres_list, num_songs):
    """Generate custom song data based on user preferences"""
    artists = [a.strip() for a in artists_str.split(",") if a.strip()]
    genres_text = ", ".join(genres_list) if genres_list else "pop"
    
    prompt = f"""Generate {num_songs} realistic song recommendations based on these preferences:
    Artists: {', '.join(artists) if artists else 'popular artists'}
    Genres: {genres_text}
    
    For each song, provide:
    1. Song Name
    2. Artist Name
    3. A brief description of the song's vibe and setting
    
    Format as JSON array with keys: song_name, artist_name, description"""
    
    model = st.session_state.gemini_client.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content(prompt)
    
    try:
        import json
        # Extract JSON from response
        import re
        json_match = re.search(r'\[.*\]', response.text, re.DOTALL)
        if json_match:
            songs = json.loads(json_match.group())
            return songs
    except:
        pass
    
    return []

def load_custom_playlist():
    artists = st.session_state.get("custom_artists", "")
    genres = st.session_state.get("custom_genres", [])
    num_songs = st.session_state.get("num_songs", 10)
    
    if not artists or not genres:
        st.error("Please enter at least one artist and select at least one genre")
        return
    
    songs = generate_custom_songs(artists, genres, num_songs)
    
    if songs:
        progress_bar = st.progress(0, "Loading custom songs to ChromaDB...")
        clear_playlist()
        
        for i, song in enumerate(songs):
            percentage = i / len(songs)
            progress_bar.progress(percentage, f"Loading song {i+1} of {len(songs)}")
            
            doc = {
                "Song_Name": song.get("song_name", "Unknown"),
                "Artist": song.get("artist_name", "Unknown"),
                "Song_URL": f"https://open.spotify.com/search/{song.get('song_name', '')}",
                "Description": song.get("description", "")
            }
            st.session_state.song_collection.add([f"{song.get('song_name', '')} {song.get('artist_name', '')}"], documents=[song.get("description", "")], metadatas=[doc])
        
        progress_bar.progress(1.0, f"Loaded {len(songs)} custom songs!")
        time.sleep(2)
        progress_bar.empty()
        st.session_state.current_pid = "custom-playlist"
        st.success(f"Loaded {len(songs)} songs based on your preferences!")
    else:
        st.error("Failed to generate songs. Try again.")

### UI ###
st.title("Vibe Check :musical_note:")

with st.container(border=True):
    st.write("**Current Playlist ID:** ", st.session_state.current_pid)
    if st.session_state.current_pid:
        disable_button = False
    else:
        disable_button = True
    st.link_button(
        "Open playlist in Spotify",
        "https://open.spotify.com/user/spotify/playlist/%s" % st.session_state.current_pid,
        disabled=disable_button)
    st.button("Clear full playlist", on_click=clear_playlist, disabled=disable_button)
    st.button("Remove a few songs from ChromaDB", on_click=remove_few_songs_from_chromadb, help="This will remove 2 random songs from ChromaDB.", disabled=disable_button)

# Choose between Spotify and Custom Playlist
playlist_option = st.radio("Choose playlist source:", ["Spotify Playlist", "Create Custom Playlist"])

if playlist_option == "Spotify Playlist":
    with st.form(key="new_playlist_form"):
        st.markdown(
        """
        Copy/paste a Spotify playlist ID into the box below and click "Load to ChromaDB".
        
        This application will:
        1. Retrieve the songs from that playlist using the Spotify API
        2. Generate descriptions of those songs using Gemini
        3. Upload the song information and descriptions to the ChromaDB Vector Store
        """
        )
        new_pid = st.text_input(
            "Sample Playlist ID: 3C5CqRlEoisNEusrgg7kEX",
            key="pid_input"
        )
        
        st.form_submit_button("Load full playlist to ChromaDB", on_click=load_playlist)

else:
    st.subheader("Create a Custom Playlist")
    st.write("Tell us your favorite artists and genres, and we'll generate a personalized playlist for you!")
    
    with st.form(key="custom_playlist_form"):
        custom_artists = st.text_input(
            "Enter your favorite artists (comma-separated)",
            placeholder="e.g., The Weeknd, Drake, Post Malone",
            key="custom_artists"
        )
        
        genres = st.multiselect(
            "Select your favorite genres",
            options=["Pop", "Hip-Hop", "Rock", "Electronic", "Jazz", "Classical", "Country", "R&B", "Indie", "Metal"],
            key="custom_genres"
        )
        
        num_songs = st.slider(
            "How many songs do you want?",
            min_value=5,
            max_value=50,
            value=10,
            key="num_songs"
        )
        
        st.form_submit_button("Generate Custom Playlist", on_click=load_custom_playlist)

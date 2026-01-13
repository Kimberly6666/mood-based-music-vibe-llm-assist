import streamlit as st


ingest_page = st.Page("./pages/ingest.py", title="Connect to Your Playlist", icon=":material/add_circle:")
query_page = st.Page("./pages/query.py", title="Find Songs", icon=":material/delete:")

pg = st.navigation([ingest_page, query_page])
st.set_page_config(page_title="YR - VibeTune", page_icon="🎵", layout="wide")

st.markdown("""
<style>
.vibetune-header {
    background: linear-gradient(135deg, #ff006e 0%, #8338ec 50%, #3a86ff 100%);
    padding: 40px 20px;
    border-radius: 15px;
    margin-bottom: 30px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
    text-align: center;
}
.vibetune-title {
    font-size: 3.5em;
    font-weight: 900;
    color: white;
    margin: 0;
    text-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    letter-spacing: -1px;
}
.vibetune-subtitle {
    font-size: 1.2em;
    color: #ffffff;
    margin: 10px 0 5px 0;
    font-weight: 500;
}
.vibetune-tagline {
    font-size: 0.95em;
    color: #e0e0e0;
    margin: 5px 0;
    font-style: italic;
}
.vibetune-powered {
    font-size: 0.9em;
    color: #b0d4ff;
    margin: 10px 0 0 0;
}
</style>
<div class="vibetune-header">
    <h1 class="vibetune-title">YR - VibeTune</h1>
    <p class="vibetune-subtitle">→ Suggests tunes into your vibe.</p>
    <p class="vibetune-tagline">Discover music that perfectly matches your mood and moment</p>
    <p class="vibetune-powered">✨ Powered by Gemini AI • ChromaDB • Spotify</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <style>
    .feature-box {
        background: linear-gradient(135deg, #ff006e 0%, #8338ec 100%);
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 15px;
        color: white;
        border-left: 4px solid #ff006e;
    }
    .feature-title {
        font-weight: 700;
        font-size: 1.1em;
        margin-bottom: 8px;
    }
    .feature-desc {
        font-size: 0.9em;
        opacity: 0.95;
    }
    </style>
    """ , unsafe_allow_html=True)
    
    st.markdown("### 🎸 VibeTune Features")
    
    st.markdown("""
    <div class="feature-box">
        <div class="feature-title">🤖 AI Mood Recognition</div>
        <div class="feature-desc">Gemini 2.5 Flash analyzes your vibe from images or text</div>
    </div>
    
    <div class="feature-box" style="background: linear-gradient(135deg, #3a86ff 0%, #8338ec 100%);">
        <div class="feature-title">🔍 Smart Song Search</div>
        <div class="feature-desc">ChromaDB finds perfect matches from your library</div>
    </div>
    
    <div class="feature-box" style="background: linear-gradient(135deg, #06ffa5 0%, #3a86ff 100%);">
        <div class="feature-title">🎨 Custom Playlists</div>
        <div class="feature-desc">Generate songs without Spotify – full creative control</div>
    </div>
    
    <div class="feature-box" style="background: linear-gradient(135deg, #ffbe0b 0%, #ff006e 100%);">
        <div class="feature-title">🎧 Spotify Connect</div>
        <div class="feature-desc">Load, search & manage your Spotify playlists</div>
    </div>
    
    <div class="feature-box" style="background: linear-gradient(135deg, #8338ec 0%, #06ffa5 100%);">
        <div class="feature-title">⚡ Vector Powered</div>
        <div class="feature-desc">Lightning-fast semantic search with ChromaDB</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    st.markdown("<p style='text-align: center; color: #888; font-size: 0.85em;'>Made for music lovers 🎵</p>", unsafe_allow_html=True)

pg.run()

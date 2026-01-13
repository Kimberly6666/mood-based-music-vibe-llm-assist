import streamlit as st
import base64
from utils.connect import intialize_connections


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
<p class="section-header">🎨 Discover Your Vibe</p>
<p class="section-desc">Upload a photo or describe your mood, and let VibeTune find the perfect songs for your moment.</p>
""", unsafe_allow_html=True)

prompt = """
    You are an AI agent that helps users find music that matches their current setting.
    Please describe the ambiance and vibe of the included image. 
    What types of music would be fitting for this setting? 
    What kind of mood is conveyed in the image?
"""

if 'user_feedback' not in st.session_state:
    st.session_state.user_feedback = ''
if 'top_songs' not in st.session_state:
    st.session_state.top_songs = ''

@st.cache_data
def get_setting_description_from_image_gemini(photo_input):
    print("get_setting_description_from_image_gemini")
    setting_description = ''
    if photo_input:
        image_bytes = photo_input.getvalue()
        base64_image = base64.b64encode(image_bytes).decode('utf-8')
        model = st.session_state.gemini_client.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content([
            prompt,
            {
                "mime_type": "image/jpeg",
                "data": base64_image
            }
        ])
        print("response", response)
        setting_description = response.text
        print(setting_description)
    return setting_description

def find_songs_chromadb(setting_description):
    print("find_songs_chromadb called")
    # ChromaDB similarity search
    results = st.session_state.song_collection.query(
        query_texts=[setting_description],
        n_results=5,
        include=["documents", "metadatas"]
    )
    # Extract metadatas which contain the song info
    top_songs = results['metadatas'][0] if results and 'metadatas' in results else []
    st.session_state.top_songs = top_songs
    return

def handle_submit():
    print('submit!')
    if st.session_state.photo_input or st.session_state.text_input:
        setting_description = get_setting_description_from_image_gemini(st.session_state.photo_input)
        full_search_query = " ".join([setting_description, st.session_state.text_input])
        st.session_state.user_feedback = full_search_query
        find_songs_chromadb(full_search_query)
    else:
        st.session_state.user_feedback = None


### UI ###

st.title("Vibe Check :musical_note:")

photo_method = st.radio(
    "Select an image upload method:",
    ["Camera", "Upload"],
)

with st.form(key="query_form"):
    st.header("Multimodal Inputs")
    if photo_method == "Camera":
        col1, col2 = st.columns([1, 1])
        with col1:
            photo_input = st.camera_input(
                "Take a picture of your setting:", 
                key="photo_input"
            )
    elif photo_method == "Upload":
        photo_input = st.file_uploader(
            "Upload a photo:",
            key="photo_input",
            type=["jpg", "jpeg", "png", "heic"]
        )
    text_input = st.text_input(
        "Write a description of your setting:",
        key="text_input"
    )
    st.form_submit_button(on_click=handle_submit)

if st.session_state['photo_input']:
    with st.container(border=True):
        st.header("Uploaded Image")
        st.image(st.session_state['photo_input'].getvalue(), width=300)

with st.container(border=True):
    st.header("Outputs")
    show_prompt = st.checkbox("Show prompt sent to the LLM")
    show_df = st.checkbox("Show data retrieved from ChromaDB")
    if st.session_state.user_feedback:
        if show_prompt:
            st.subheader("Prompt")
            with st.container(border=True):
                st.write(st.session_state.user_feedback)
        if show_df:
            st.subheader("Best Matches Retrieved from ChromaDB")
            st.dataframe(
                st.session_state.top_songs,
                column_config={
                    "Song_URL": st.column_config.LinkColumn()
                }
            )
        st.subheader("Top Recommended Songs")
        for song in st.session_state.top_songs:
            name = song.get("Song_Name", "N/A")
            artist = song.get("Artist", "N/A")
            url = song.get("Song_URL", "")
            st.write("- [%s - %s](%s)" % (name, artist, url))
    else:
        st.info("No photo or text input uploaded.")
    
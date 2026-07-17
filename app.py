import streamlit as st

from utils.llm import start_chat, get_story
from utils.generate import generate_image
from utils.tts import text_to_speech


st.set_page_config(
    page_title="Narrative AI ",
    page_icon="📖",
    layout="wide"
)

st.title("📖 Narrative AI ")
st.caption("Create interactive AI-powered visual stories.")

# Sidebar 

st.sidebar.header("Story Settings")

genre = st.sidebar.selectbox(
    "Story Genre",
    [
        "Fantasy",
        "Adventure",
        "Sci-Fi",
        "Mystery",
        "Horror"
    ]
)

style = st.sidebar.selectbox(
    "Art Style",
    [
        "Anime",
        "Realistic",
        "Watercolor",
        "Pixel Art",
        "Cyberpunk"
    ]
)

# Session State

if "client" not in st.session_state:
    st.session_state.client = start_chat()

if "story" not in st.session_state:
    st.session_state.story = None

# Start Story 

if st.button("🚀 Start Story", use_container_width=True):

    prompt = f"""
Create a {genre} story.

Art style: {style}.

Return JSON only.
"""

    with st.spinner("Generating your story..."):

        st.session_state.story = get_story(
            st.session_state.client,
            prompt
        )

#Display Story 

if st.session_state.story:

    story = st.session_state.story

    image = generate_image(
        story["image_prompt"]
    )

    if image:
        st.image(
            image,
            use_container_width=True
        )

    st.divider()

    st.subheader("📜 Story")

    with st.container(border=True):
        st.write(story["story_text"])

    audio = text_to_speech(
        story["story_text"]
    )

    st.audio(audio)

    st.divider()

    st.subheader("⚔️ Choose Your Next Move")

    for option in story["options"]:

        if st.button(
            option,
            use_container_width=True
        ):

            with st.spinner("Continuing story..."):

                st.session_state.story = get_story(
                    st.session_state.client,
                    option
                )

            st.rerun()
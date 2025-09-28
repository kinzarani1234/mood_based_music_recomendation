import streamlit as st
from mood_text import detect_text_mood
from mood_face import detect_face_mood
from youtube_search import get_songs   # 👈 naya helper import

st.set_page_config(page_title="AI Mood-Based Music Recommender", page_icon="🎵")

st.title("🎶 AI Mood-Based Music Recommender")
st.write("Detect your mood from text or face and get a playlist recommendation!")

option = st.radio("Choose Input Method", ["Text", "Face"])

# 👇 User ko language choose karne ka option
language = st.selectbox("Choose Language", ["English", "Hindi", "Urdu", "Punjabi"])

if option == "Text":
    user_input = st.text_area("How are you feeling today?")
    if st.button("Detect Mood"):
        if user_input.strip():
            mood = detect_text_mood(user_input)
            st.success(f"Detected Mood: **{mood}**")

            st.subheader(f"Recommended {language} Songs 🎧")
            songs = get_songs(mood, language)
            for song in songs:
                st.write(f"- [{song['title']}]({song['link']})")
        else:
            st.warning("Please enter some text.")

elif option == "Face":
    uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    if uploaded_file is not None:
        with open("temp.jpg", "wb") as f:
            f.write(uploaded_file.read())

        st.image("temp.jpg", caption="Uploaded Image", width=200)

        if st.button("Detect Mood"):
            mood = detect_face_mood("temp.jpg")
            st.success(f"Detected Mood: **{mood}**")

            st.subheader(f"Recommended {language} Songs 🎧")
            songs = get_songs(mood, language)
            for song in songs:
                st.write(f"- [{song['title']}]({song['link']})")

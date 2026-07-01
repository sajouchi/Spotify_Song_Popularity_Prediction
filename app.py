import streamlit as st
import joblib
import pandas as pd

st.set_page_config(
    page_title="Spotify Popularity Predictor",
    page_icon="🎧",
    layout="centered"
)

model = joblib.load(r'model.pkl') # final build model(+ data transformation pipeline)

st.markdown("""
<style>
    h1, h2, h3 {
        color: #1DB954;
    }

    div[data-testid="stForm"] {
        background-color: #f8f9fa;
        padding: 25px;
        border-radius: 15px;
        border: 1px solid #e6e6e6;
    }

    .stButton>button {
        background-color: #1DB954;
        color: white;
        font-weight: bold;
        border-radius: 25px;
        height: 45px;
        width: 100%;
        border: none;
    }

    .stButton>button:hover {
        background-color: #17a74a;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("## 🎧 :green[Spotify] Popularity Predictor")
st.caption("Predict whether your song has hit-potential using Spotify audio features")

with st.form("song_form"):
    st.markdown("### 🎼 Track Metadata")
    year = st.slider("Release Year", 1950, 2025, 2018)
    duration_ms = st.slider("Duration (ms)", 60000, 600000, 200000)
    explicit = st.selectbox("Explicit Content?", [0, 1])

    st.markdown("### 🎶 Audio Characteristics")
    col1, col2 = st.columns(2)

    with col1:
        danceability = st.slider("Danceability", 0.0, 1.0, 0.5)
        energy = st.slider("Energy", 0.0, 1.0, 0.6)
        acousticness = st.slider("Acousticness", 0.0, 1.0, 0.3)
        instrumentalness = st.slider("Instrumentalness", 0.0, 1.0, 0.0)

    with col2:
        valence = st.slider("Valence (Mood)", 0.0, 1.0, 0.5)
        liveness = st.slider("Liveness", 0.0, 1.0, 0.2)
        speechiness = st.slider("Speechiness", 0.0, 1.0, 0.1)
        loudness = st.slider("Loudness (dB)", -60.0, 0.0, -10.0)


    st.markdown("### 🎹 Musical Details")
    key = st.selectbox("Key", list(range(12)))
    mode = st.selectbox("Mode (0 = Minor, 1 = Major)", [0, 1])
    tempo = st.slider("Tempo (BPM)", 50.0, 250.0, 120.0)

    submit = st.form_submit_button("🎯 Predict Popularity")

if submit:
    new_song_input = {
        'year': float(year),
        'acousticness': float(acousticness),
        'danceability': float(danceability),
        'duration_ms': float(duration_ms),
        'energy': float(energy),
        'explicit': float(explicit),
        'instrumentalness': float(instrumentalness),
        'key': float(key),
        'liveness': float(liveness),
        'loudness': float(loudness),
        'mode': float(mode),
        'speechiness': float(speechiness),
        'tempo': float(tempo),
        'valence': float(valence)
    }

    with st.spinner("🎧 Analyzing your track..."):
        result = model.predict(pd.DataFrame([new_song_input]))
    if result[0] == 1:
        st.success("😊 **Middle Line Popularity Potential!** This track may grab attention to a level.")
        st.progress(80)
    elif result[0] == 2:
        st.success("🔥 **High Popularity Potential!** This track sounds hit-ready.")
        st.progress(99)
    else:
        st.warning("🎵 **Lower Popularity Potential.** Could be niche or experimental.")
        st.progress(35)

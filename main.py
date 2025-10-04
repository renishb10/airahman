import streamlit as st
from app.app import MusicLLM
from app.utils import *
from io import BytesIO
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AIRahman - Your AI Music Composer",layout="centered")
st.title("AIRahman - Your AI Music Composer")
st.markdown("Compose AI Music by describing the style and content")

music_input = st.text_input("Describe the music you want to compose")
style = st.selectbox("Choose a style" , ["Sad" , "Happy" , "Jazz" , "Romantic" , "Extreme"])

if st.button("Compose Music") and music_input:
    generator = MusicLLM()

    with st.spinner("Generating music"):
        melody = generator.generate_melody(music_input)
        harmony = generator.generate_harmony(melody)
        rhythm = generator.generate_rythm(melody)
        composition = generator.adapt_style(style,melody,harmony,rhythm)


        melody_notes = melody.split()
        melody_freqs = note_to_frequency(melody_notes)


        harmony_chords = harmony.split()
        harmony_notes=[]
        for chord in harmony_chords:
            harmony_notes.extend(chord.split('-'))

        harmony_freqs = note_to_frequency(harmony_notes)


        all_freqs = melody_freqs+harmony_freqs


        wav_bytes = generate_wavebytes(all_freqs)
    

    st.audio(BytesIO(wav_bytes), format='audio/wav')

    st.success("Music composed sucessfully....")

    with st.expander("Composition Summary"):
        st.text(composition)
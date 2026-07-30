import streamlit as st
import edge_tts 
import asyncio
import io


st.title("Convert Text To Sound")

text = st.text_area("Write text here")

lang = st.selectbox("Choose language", ["عربي", "English"])
voices = {
    "عربي": {
        "زارية": "ar-SA-ZariyahNeural",
        "شاكر": "ar-EG-ShakirNeural"
    },
    
            "English": {
        " غاي (رجل - أمريكا)":       "en-US-GuyNeural",
        " جيني (امرأة - أمريكا)":    "en-US-JennyNeural",
        " رايان (رجل - بريطانيا)":   "en-GB-RyanNeural",
        " ليبي (امرأة - بريطانيا)": "en-GB-LibbyNeural",
    },
}
voice_label = st.selectbox("Choose Voice", list(voices[lang].keys()))
voice_id = voices[lang][voice_label]
async def generate_audio(text, voice_id):
    communicate = edge_tts.Communicate(text, voice_id)

    audio_chunks = []

    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_chunks.append(chunk["data"])

    return b"".join(audio_chunks)


if st.button("Convert"):
    if text:
        audio_bytes = asyncio.run(generate_audio(text, voice_id))
        st.audio(audio_bytes, format="audio/mp3")
    else:
        st.warning("Write your text first")


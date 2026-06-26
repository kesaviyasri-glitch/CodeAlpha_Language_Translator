import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import re

# Page Configuration
st.set_page_config(page_title="AI Smart Translator", page_icon="🌐", layout="centered")

st.title("🌐 AI Smart Multi-Modal Translator")
st.write("Translate Text easily into any language and listen to the audio output!")

# Get available languages from deep-translator
try:
    langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
    lang_options = {k.title(): v for k, v in langs_dict.items()}
except Exception:
    lang_options = {"Tamil": "ta", "English": "en", "Hindi": "hi", "Malayalam": "ml", "Telugu": "te", "French": "fr", "Spanish": "es"}

# UI Layout
col1, col2 = st.columns(2)

with col1:
    src_lang_name = st.selectbox("Source Language (Irundhu)", options=["Auto Detect"] + list(lang_options.keys()))
with col2:
    target_lang_name = st.selectbox("Target Language (Kku)", options=list(lang_options.keys()), index=list(lang_options.keys()).index("Tamil") if "Tamil" in lang_options else 0)

# Text Input
input_text = st.text_area("Inga text-a ezhudhunga / Type your text here:", height=150)

if st.button("Translate ✨", use_container_width=True):
    if input_text.strip() == "":
        st.warning("Pls enter some text to translate!")
    else:
        with st.spinner("Translating..."):
            try:
                dest_code = lang_options[target_lang_name]
                
                # Smart Punctuation Spacing Fixer for Python 3.14
                cleaned_text = re.sub(r'\s*([,.?!])\s*', r'\1 ', input_text)
                cleaned_text = cleaned_text.strip()
                
                if src_lang_name == "Auto Detect":
                    translated_text = GoogleTranslator(source='auto', target=dest_code).translate(cleaned_text)
                else:
                    src_code = lang_options[src_lang_name]
                    translated_text = GoogleTranslator(source=src_code, target=dest_code).translate(cleaned_text)
                
                # Display Results
                st.success("### Translated Text:")
                st.write(translated_text)
                
                # Unique Feature: Text to Speech (Audio Output)
                st.write("---")
                st.write("🔊 **Listen to Translation:**")
                tts = gTTS(text=translated_text, lang=dest_code, slow=False)
                tts.save("translated_audio.mp3")
                st.audio("translated_audio.mp3", format="audio/mp3")
                
            except Exception as e:
                st.error(f"Error: {e}. Konjam thirumba try pannunga!")

from dotenv import load_dotenv
import os
import google.generativeai as genai
import streamlit as st


load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")  
genai.configure(api_key=api_key)


def translate_text(text, source_language, target_language):
    model = genai.GenerativeModel('gemini-2.5-flash')
    prompt = (
        f"Translate the following text from {source_language} to {target_language}: {text}"
    )
    response = model.generate_content([prompt])
    return response.text


st.set_page_config(page_title="AI-Powered Language Translator", page_icon="🌐")
st.header("🌐 AI Powered Language Translator")


text = st.text_area("✍️ Enter text to translate:")
source_language = st.selectbox("🌐 Select source language:", ["English", "Spanish", "French", "German", "Chinese"])
target_language = st.selectbox("🌍 Select target language:", ["English", "Spanish", "French", "German", "Chinese"])

if st.button("🔄 Translate"):
    if text and source_language and target_language:
        try:
            translated_text = translate_text(text, source_language, target_language)
            st.subheader("📘 Translated Text:")
            st.write(translated_text)
        except Exception as e:
            st.error(f"⚠️ Error: {str(e)}")
    else:
        st.warning("⚠️ Please fill in all fields.")

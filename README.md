# 🌐 AI-Powered Language Translator

A multilingual translation app powered by Google's Gemini AI.

## Setup

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file and add your Google API key:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```
4. Run the app:
   ```bash
   streamlit run translang.py
   ```

## Features
- Translate between English, Spanish, French, German, and Chinese
- Powered by Gemini 2.5 Flash AI model
- Clean and intuitive user interface

## Requirements
- Python 3.x
- streamlit
- google-generativeai
- python-dotenv

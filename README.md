# 🌐 TransLang - AI-Powered Language Translator

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A production-ready multilingual translation application powered by Google's Gemini 2.5 Flash AI model. TransLang provides accurate, context-aware translations through an intuitive web interface built with Streamlit.

## 📋 Table of Contents

- [Features](#-features)
- [Demo](#-demo)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Supported Languages](#-supported-languages)
- [Architecture](#-architecture)
- [Error Handling](#-error-handling)
- [Contributing](#-contributing)
- [License](#-license)
- [Support](#-support)

## ✨ Features

- **Multi-Language Support**: Translate between 5 major languages (English, Spanish, French, German, Chinese)
- **AI-Powered**: Leverages Google's advanced Gemini 2.5 Flash model for accurate, context-aware translations
- **Real-Time Translation**: Instant translation with a simple button click
- **User-Friendly Interface**: Clean, intuitive Streamlit-based web UI
- **Error Handling**: Comprehensive error handling and user feedback
- **Environment Security**: Secure API key management using environment variables
- **Lightweight**: Minimal dependencies for easy deployment

## 🎥 Demo

Simply enter your text, select source and target languages, and click translate to get instant AI-powered translations.

## 📦 Prerequisites

Before you begin, ensure you have met the following requirements:

- **Python**: Version 3.8 or higher
- **Google API Key**: A valid Google AI API key with Gemini API access
- **pip**: Python package installer
- **Internet Connection**: Required for API calls to Google's Gemini service

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Andrew-Kevin-007/translang.git
cd translang
```

### 2. Create a Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

### API Key Setup

1. **Obtain a Google API Key:**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Sign in with your Google account
   - Create a new API key or use an existing one

2. **Create Environment File:**
   
   Create a `.env` file in the project root directory:
   ```bash
   # Windows
   type nul > .env
   
   # macOS/Linux
   touch .env
   ```

3. **Add Your API Key:**
   
   Open the `.env` file and add your Google API key:
   ```env
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

   **⚠️ Security Note:** Never commit your `.env` file to version control. Ensure it's listed in `.gitignore`.

## 💻 Usage

### Running the Application

Start the Streamlit application:

```bash
streamlit run translang.py
```

The application will automatically open in your default web browser at `http://localhost:8501`.

### Using the Translator

1. **Enter Text**: Type or paste the text you want to translate in the text area
2. **Select Source Language**: Choose the language of your input text
3. **Select Target Language**: Choose the language you want to translate to
4. **Translate**: Click the "🔄 Translate" button
5. **View Results**: The translated text will appear below the button

### Example Use Cases

- **Document Translation**: Translate emails, documents, or messages
- **Language Learning**: Understand foreign language content
- **Communication**: Break language barriers in international communication
- **Content Localization**: Prepare content for different markets

## 🌍 Supported Languages

| Language | Code | Support Level |
|----------|------|---------------|
| English  | en   | Full          |
| Spanish  | es   | Full          |
| French   | fr   | Full          |
| German   | de   | Full          |
| Chinese  | zh   | Full          |

*Additional languages can be easily added by modifying the language selection options in the source code.*

## 🏗️ Architecture

### Project Structure

```
translang/
├── translang.py          # Main application file
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (not in repo)
├── .gitignore           # Git ignore file
└── README.md            # Project documentation
```

### Technology Stack

- **Frontend**: [Streamlit](https://streamlit.io) - Web application framework
- **AI Model**: [Google Gemini 2.5 Flash](https://ai.google.dev/) - Translation engine
- **API Client**: [google-generativeai](https://pypi.org/project/google-generativeai/) - Python SDK for Gemini API
- **Configuration**: [python-dotenv](https://pypi.org/project/python-dotenv/) - Environment variable management

### Application Flow

```mermaid
graph LR
    A[User Input] --> B[Streamlit UI]
    B --> C[translate_text Function]
    C --> D[Gemini API]
    D --> E[AI Translation]
    E --> F[Response]
    F --> B
    B --> G[Display Result]
```

## 🛡️ Error Handling

The application includes comprehensive error handling:

- **Missing API Key**: Alerts if the Google API key is not configured
- **API Errors**: Catches and displays API-related errors
- **Input Validation**: Warns users if required fields are empty
- **Network Issues**: Handles connection timeouts and network failures

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork the Repository**
2. **Create a Feature Branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Commit Your Changes**
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```
4. **Push to the Branch**
   ```bash
   git push origin feature/AmazingFeature
   ```
5. **Open a Pull Request**

### Development Guidelines

- Follow PEP 8 style guidelines
- Add comments for complex logic
- Update documentation for new features
- Test thoroughly before submitting

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Common Issues

**Issue**: "API Key not found"
- **Solution**: Ensure your `.env` file exists and contains a valid `GOOGLE_API_KEY`

**Issue**: "Translation fails"
- **Solution**: Check your internet connection and verify API key permissions

**Issue**: "Module not found"
- **Solution**: Run `pip install -r requirements.txt` to install all dependencies

### Getting Help

- **Bug Reports**: [Open an issue](https://github.com/Andrew-Kevin-007/translang/issues)
- **Feature Requests**: [Submit a feature request](https://github.com/Andrew-Kevin-007/translang/issues/new)
- **Questions**: [Start a discussion](https://github.com/Andrew-Kevin-007/translang/discussions)

---

**Built with ❤️ using Google Gemini AI and Streamlit by Me!**

*For more information about Google's Gemini API, visit the [official documentation](https://ai.google.dev/docs).*

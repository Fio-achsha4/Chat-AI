# Chat AI –  An AI Assistant

Chat AI is an AI-powered chatbot built using Python, Streamlit and Google's Gemini API. Provides an interactive conversation between user and assistant. It can answer general questions and is also specialized in cybersecurity related features.

## Features

- **AI Assistant:** Answers general questions and provides helpful responses.
- **Scam Message Detector:** Finds suspicious words in messages and explains its warning signs.
- **Email Security:** Examines emails for suspicious keywords, false information, and various phishing indications.
- **Password Security Advisor:** Suggest strong password creations and account security awareness.
- **Fake URL Detector:** Examines URLs for potential suspicion and security risks, checks with real evidence and certificated URL.
- **Model Switches:** Switches to next model when first model is busy or encounters an error.
- **Interactive Interface:** Provides a conversational interface with Streamlit.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Python-dotenv

## Project Structure

```text
Stream-AI/
│
├── application/
│   ├── .env.example
│   ├── backend.py
│   ├── frontend.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Download the repository

- Download the project as ZIP file and extract to your computer.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API Key

Create a `.env` file inside the `application` folder.

Add your Gemini API key:

```env
Gemini_api_key=your_api_key_here
```

### 5. Run the Application

Change to the application folder:

```bash
cd application
```

Start Stream AI:

```bash
python -m streamlit run frontend.py
```

## Security Note

This project provides an AI-assisted security awareness and preliminary analysis. Its responses however is not to be treated as definite proof that a message, email, or URL is safe or malicious. Make sure to verify using trusted sources.

## Author

Developed as a Python and Generative AI project.

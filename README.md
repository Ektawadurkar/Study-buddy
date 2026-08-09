# AI Chatbot

A simple AI-powered chatbot built with **Python, Gradio, and Google's Gemini API**. The chatbot provides clear and concise responses and maintains the conversation context during a chat session.

## Features

* 🤖 AI-powered conversations using Google Gemini
* 💬 Interactive chat interface using Gradio
* 🧠 Conversation history support
* ⚙️ Custom system instructions
* 🔐 API key stored securely using environment variables
* 🐍 Built with Python

## Technologies Used

* Python
* Gradio
* Google Gemini API
* Google GenAI SDK
* python-dotenv

## Project Structure

```text
AI-Chatbot/
│
├── chatbot.py
├── requirements.txt
├── .gitignore
└── .env
```

> `.env` is not included in the repository because it contains the private Gemini API key.

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ektawadurkar/Study-buddy.git
cd Study-buddy
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the `.env` file

Create a file named `.env` in the project folder:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace `your_gemini_api_key_here` with your own Gemini API key.

**Never upload the `.env` file to GitHub.**

### 5. Run the chatbot

```bash
python chatbot.py
```

Gradio will provide a local URL. Open that URL in your browser to use the chatbot.

## Security

The Gemini API key is loaded from an environment variable instead of being written directly in the source code.

The `.gitignore` file prevents the `.env` file from being uploaded to GitHub.

## Author

**Ekta Wadurkar**

GitHub: https://github.com/Ektawadurkar

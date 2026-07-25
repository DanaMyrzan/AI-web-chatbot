# AI Web Chatbot

A simple, locally hosted AI-powered web chatbot built with Python, Flask, and the OpenAI Responses API.

The application enables users to interact with GPT models through a clean web interface while demonstrating REST API integration, frontend-backend communication, and secure API key management using environment variables.

## Features

- AI-powered chat interface
- GPT-4.1 Nano and GPT-4.1 Mini model selection
- OpenAI Responses API integration
- Flask-based REST backend
- Responsive web interface
- Loading indicator
- Keyboard shortcuts (Enter to send)
- Error handling
- Secure API key management using environment variables

## Tech Stack

- Python
- Flask
- OpenAI Python SDK
- HTML
- CSS
- JavaScript

## Project Structure

```text
ai-web-chatbot/
├── static/
│   ├── app.js
│   └── style.css
├── templates/
│   └── index.html
├── .env.example
├── .gitignore
├── app.py
├── README.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Gizemgoker/AI-web-chatbot.git
```

Navigate to the project directory:

```bash
cd AI-web-chatbot
```

Create a `.env` file based on `.env.example` and add your OpenAI API key:

```text
OPENAI_API_KEY=your_openai_api_key_here
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

## Screenshot

![Chatbot Screenshot](screenshot.png)

## Future Improvements

- Conversation history
- Streaming AI responses
- Docker support
- User authentication
- Cloud deployment (e.g. Render)

## Author

Gizem Göker

GitHub: https://github.com/Gizemgoker
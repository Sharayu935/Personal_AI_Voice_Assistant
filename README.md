# Personal AI Voice Assistant

Personal AI Voice Assistant is a Python-based desktop application designed to make everyday computer interactions easier through artificial intelligence, voice interaction, and automation.

The application provides a graphical interface where users can ask questions, give commands, interact using voice, and prepare WhatsApp messages.

## Features

- AI-powered question answering and conversations.
- Voice input and spoken responses.
- Text-based command processing.
- Execution of supported system commands.
- WhatsApp message preparation with user confirmation.
- Desktop graphical interface with chat functionality.

## Technologies

- Python
- CustomTkinter
- Tkinter
- Threading
- AI API Integration
- Speech Recognition
- Text-to-Speech

## Project Structure

```text
Personal_AI_Voice_Assistant/
│
├── assistant/
│   ├── brain.py
│   ├── commands.py
│   ├── config.py
│   ├── voice.py
│   └── whatsapp.py
│
├── main.py
├── requirements.txt
├── run.bat
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd Personal_AI_Voice_Assistant
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Working

The application accepts input through text or voice. Based on the input, the command classifier determines whether the request should be handled as an AI query, a system command, or a WhatsApp action.

The corresponding module processes the request and returns a response through the graphical interface and voice engine.

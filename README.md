# Jarvis — Personal AI Voice Assistant

A Windows desktop assistant with text chat, voice input/output, general AI answers, basic computer control, and WhatsApp Web message preparation.

## Features

- Text chat with a Gemini-powered AI assistant.
- Voice input using microphone speech recognition (English - India).
- Spoken responses using Windows text-to-speech.
- Opens Notepad, Calculator, YouTube, Google, Gmail and WhatsApp Web.
- WhatsApp message workflow with recipient verification and a separate send confirmation.

## 1. Requirements

- Windows 10 or Windows 11.
- Python 3.11 or 3.12 (64-bit recommended).
- Internet connection for Gemini, speech recognition and WhatsApp Web.
- Microphone for voice input.
- A Google AI Studio API key for general AI answers.
- WhatsApp Web logged in for WhatsApp automation.

## 2. Install

Open Command Prompt inside this folder and run:

```bash
py -3.12 -m venv .venv
.venv\\Scripts\\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If `PyAudio` fails to install, use a compatible Python 3.11/3.12 64-bit installation and retry. Microphone input depends on PyAudio and Windows audio drivers.

## 3. Configure Gemini

1. Copy `.env.example` and rename the copy to `.env`.
2. Get an API key from Google AI Studio: https://aistudio.google.com/app/apikey
3. Paste it after `GOOGLE_API_KEY=` in `.env`.
4. Save the file.

The default model is `gemini-3.5-flash-lite`. If your Google AI Studio account does not have access to that model, replace `GEMINI_MODEL` with a model currently available to your API key.

Do not share your `.env` file or upload it to GitHub.

## 4. Configure WhatsApp contact names

Open `contacts.json` and replace the example number with the contact's full number including country code, without `+` or spaces.

Example format:

```json
{
  "Pooja": "919876543210"
}
```

Use the contact's actual WhatsApp number. Do not leave the placeholder number.

## 5. Run

Double-click `run.bat`, or run:

```bash
python main.py
```

## 6. Example commands

- `Open Notepad`
- `Open YouTube`
- `Open Google`
- `Open Calculator`
- `What time is it?`
- `Explain TCP/IP model`
- `Send message hii to Pooja on WhatsApp`

For WhatsApp, Jarvis opens the configured number's chat. Verify that it is the correct person. Click the in-app button to prepare the message, review the text in WhatsApp, and then click **Confirm and send**. The app does not send until you explicitly confirm.

## Project structure

```text
Personal_AI_Voice_Assistant/
├── main.py
├── run.bat
├── requirements.txt
├── .env.example
├── contacts.json
├── README.md
└── assistant/
    ├── __init__.py
    ├── brain.py
    ├── commands.py
    ├── config.py
    ├── voice.py
    └── whatsapp.py
```

## Important limitations

- This is a starter project, not a fully autonomous computer-use agent.
- Voice recognition uses Google's speech recognition service and needs internet access.
- Gemini answers require a valid API key and an accessible model.
- WhatsApp Web automation depends on the browser being open, logged in, and focused on the correct chat. Always verify the recipient and message before sending.
- The assistant only supports the application commands implemented in `assistant/commands.py`. Add new commands there.
- Never use this project to send unsolicited or bulk messages.

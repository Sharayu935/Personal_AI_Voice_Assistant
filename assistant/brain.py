import os
from dotenv import load_dotenv
from assistant.config import BASE_DIR

load_dotenv(BASE_DIR / ".env")

def ask_ai(prompt: str) -> str:
    """Send a general question to Gemini. Requires GOOGLE_API_KEY in .env."""
    api_key = os.getenv("GOOGLE_API_KEY", "").strip()
    if not api_key:
        return ("The AI connection is not configured yet. Add your Google AI API key to the .env file, "
                "then restart Jarvis. Computer commands can still work without an API key.")
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
        response = client.models.generate_content(model=model, contents=prompt)
        return response.text or "I couldn't generate a response. Please try again."
    except Exception as exc:
        return f"I couldn't connect to the AI service. Check your API key, internet connection and model name. Details: {exc}"

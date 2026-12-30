
import re
import subprocess
import webbrowser
from datetime import datetime
from difflib import SequenceMatcher


APP_ALIASES = {
    "notepad": ["notepad", "note pad", "notepd", "notpad"],
    "calculator": ["calculator", "calculater", "calc", "calcuator"],
    "youtube": ["youtube", "you tube", "youtub", "yutube"],
    "google": ["google", "googel", "gogle", "googl"],
    "gmail": ["gmail", "g mail", "gmal"],
    "whatsapp": ["whatsapp", "whats app", "whatsap", "watsapp"],
    "chrome": ["chrome", "chrom", "crome", "google chrome"],
}


def compact(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


def similarity(a, b):
    return SequenceMatcher(None, compact(a), compact(b)).ratio()


def contains_fuzzy_phrase(text, aliases, threshold=0.82):
    words = re.findall(r"[a-z0-9]+", text.lower())

    for alias in aliases:
        alias_words = alias.lower().split()

        for start in range(len(words)):
            for size in range(1, len(alias_words) + 2):
                candidate = " ".join(words[start:start + size])

                if candidate and similarity(candidate, alias) >= threshold:
                    return True

    return False


def classify_command(text):
    low = text.lower().strip()

    send_intent = any(
        word in low.split()
        for word in ["send", "message", "text", "write"]
    )

    whatsapp = contains_fuzzy_phrase(
        low, APP_ALIASES["whatsapp"], 0.82
    )

    if send_intent and whatsapp:
        return "whatsapp"

    first_word = re.findall(r"[a-z]+", low)

    if first_word and any(
        similarity(first_word[0], verb) >= 0.75
        for verb in ["open", "launch", "start"]
    ):
        return "command"

    if any(x in low for x in ["what time", "current time", "today's date", "date today"]):
        return "command"

    return "ai"


def matched_app(text):
    for app, aliases in APP_ALIASES.items():
        if contains_fuzzy_phrase(text, aliases):
            return app

    return None


def handle_command(text):
    low = text.lower().strip()

    if "time" in low:
        return "The current time is " + datetime.now().strftime("%I:%M %p")

    if "date" in low:
        return "Today's date is " + datetime.now().strftime("%d %B %Y")

    app = matched_app(low)

    if app == "notepad":
        subprocess.Popen(["notepad.exe"])
        return "Opening Notepad."

    elif app == "calculator":
        subprocess.Popen(["calc.exe"])
        return "Opening Calculator."

    elif app == "youtube":
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."

    elif app == "google":
        webbrowser.open("https://www.google.com")
        return "Opening Google."

    elif app == "gmail":
        webbrowser.open("https://mail.google.com")
        return "Opening Gmail."

    elif app == "whatsapp":
        webbrowser.open("https://web.whatsapp.com")
        return "Opening WhatsApp."

    elif app == "chrome":
        subprocess.Popen(["cmd", "/c", "start", "", "chrome"])
        return "Opening Google Chrome."

    match = re.search(
        r"(?:open|launch|start)\s+((?:https?://)?[a-z0-9.-]+\.[a-z]{2,}(?:/\S*)?)",
        low
    )

    if match:
        url = match.group(1)

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        webbrowser.open(url)
        return f"Opening {url}."

    return "I don't recognize that command yet. Try opening Notepad, YouTube, Google or Calculator."

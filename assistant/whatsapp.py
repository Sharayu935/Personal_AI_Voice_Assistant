
import json
import re
import subprocess
import time
from pathlib import Path
from difflib import SequenceMatcher
from urllib.parse import quote

import pyautogui
import pyperclip

from assistant.config import BASE_DIR


def load_contacts():
    path = BASE_DIR / "contacts.json"

    if not path.exists():
        return {}

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def compact(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


def similarity(a, b):
    return SequenceMatcher(
        None,
        compact(a),
        compact(b)
    ).ratio()


def parse_request(text):

    pattern = (
        r"(?:send|write|text)\s+"
        r"(.+?)\s+to\s+(.+?)\s+"
        r"(?:on|via|using)\s+"
        r"whats\s*app"
    )

    match = re.search(pattern, text, re.I)

    if not match:
        # Also accept common misspellings.
        words = text.strip().split()

        if len(words) < 4:
            return None, None

        message = " ".join(words[1:-3])
        recipient = words[-3]

        if similarity(words[-1], "whatsapp") < 0.72:
            return None, None

        return message.strip(), recipient.strip()

    return (
        match.group(1).strip().strip("\"'"),
        match.group(2).strip()
    )


def open_whatsapp_desktop():

    # Windows WhatsApp application protocol
    subprocess.Popen(
        ["cmd", "/c", "start", "", "whatsapp:"],
        shell=False
    )

    time.sleep(5)


def prepare_whatsapp_message(text):

    message, recipient = parse_request(text)

    if not message or not recipient:
        return {
            "ok": False,
            "message": "Try: Send hii to Pooja on WhatsApp."
        }

    contacts = load_contacts()

    contact_key = None

    for name in contacts:

        if similarity(name, recipient) >= 0.78:
            contact_key = name
            break

    if not contact_key:
        return {
            "ok": False,
            "message": f"Contact {recipient} not found in contacts.json."
        }

    phone = re.sub(
        r"\D",
        "",
        str(contacts[contact_key])
    )

    if len(phone) < 10:
        return {
            "ok": False,
            "message": "Invalid contact number."
        }

    open_whatsapp_desktop()

    return {
        "ok": True,
        "message": f"WhatsApp Desktop opened. Search for {contact_key} and verify the contact.",
        "message_text": message,
        "recipient": contact_key,
        "phone": phone
    }


def type_message(message):

    # Copy message into clipboard
    pyperclip.copy(message)

    # Paste into currently selected WhatsApp chat
    time.sleep(1)
    pyautogui.hotkey("ctrl", "v")


def send_current_message():

    # Send only after explicit user confirmation
    pyautogui.press("enter")

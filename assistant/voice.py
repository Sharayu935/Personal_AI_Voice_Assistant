import threading
import pyttsx3
import speech_recognition as sr

class VoiceEngine:
    def __init__(self, on_text, on_status):
        self.on_text = on_text
        self.on_status = on_status
        self._tts_lock = threading.Lock()

    def speak(self, text):
        def run():
            try:
                with self._tts_lock:
                    engine = pyttsx3.init()
                    engine.setProperty("rate", 175)
                    engine.say(text)
                    engine.runAndWait()
                    engine.stop()
            except Exception as exc:
                self.on_status(f"Voice output issue: {exc}")
        threading.Thread(target=run, daemon=True).start()

    def listen_once(self):
        def run():
            recognizer = sr.Recognizer()
            try:
                with sr.Microphone() as source:
                    self.on_status("Adjusting microphone...")
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    self.on_status("Speak now...")
                    audio = recognizer.listen(source, timeout=6, phrase_time_limit=12)
                text = recognizer.recognize_google(audio, language="en-IN")
                self.on_text(text)
            except sr.WaitTimeoutError:
                self.on_text("")
            except sr.UnknownValueError:
                self.on_text("")
            except Exception as exc:
                self.on_status(f"Microphone error: {exc}")
                self.on_text("")
        threading.Thread(target=run, daemon=True).start()

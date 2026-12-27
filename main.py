
import customtkinter as ctk
import tkinter as tk
import threading

from assistant.brain import ask_ai
from assistant.commands import handle_command, classify_command
from assistant.voice import VoiceEngine
from assistant.whatsapp import prepare_whatsapp_message
from assistant.config import APP_NAME


# ---------------- THEME ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BG = "#070D18"
PANEL = "#0D192B"
BLUE = "#168BFF"
CYAN = "#00D9FF"
WHITE = "#F4F8FF"
MUTED = "#8CA3BD"


class JarvisApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title(APP_NAME)
        self.geometry("1150x760")
        self.minsize(850, 650)
        self.configure(fg_color=BG)

        self.busy = False
        self.pending_whatsapp = None
        self.page = "home"

        self.voice = VoiceEngine(
            self.on_voice_text,
            self.set_status
        )

        self.build_ui()

        self.add_message(
            "assistant",
            "Hello! I am Jarvis. How can I help you today?"
        )

    # ---------------- MAIN UI ----------------

    def build_ui(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # HEADER

        header = ctk.CTkFrame(
            self,
            height=65,
            fg_color=PANEL,
            corner_radius=0
        )

        header.grid(row=0, column=0, sticky="ew")
        header.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            header,
            text="JARVIS",
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color=CYAN
        ).grid(
            row=0,
            column=0,
            padx=30,
            pady=15,
            sticky="w"
        )

        nav = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        nav.grid(row=0, column=1, padx=25)

        self.home_btn = ctk.CTkButton(
            nav,
            text="⌂  Home",
            width=105,
            fg_color="#183B61",
            hover_color="#245785",
            command=lambda: self.show_page("home")
        )

        self.home_btn.pack(side="left", padx=5)

        self.message_btn = ctk.CTkButton(
            nav,
            text="▤  Messages",
            width=115,
            fg_color="transparent",
            hover_color="#183B61",
            command=lambda: self.show_page("messages")
        )

        self.message_btn.pack(side="left", padx=5)

        # MAIN CONTENT

        self.content = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0
        )

        self.content.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=20,
            pady=10
        )

        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(0, weight=1)

        # HOME PAGE

        self.home_page = ctk.CTkFrame(
            self.content,
            fg_color=BG
        )

        self.home_page.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.home_page.grid_columnconfigure(0, weight=1)
        self.home_page.grid_rowconfigure(0, weight=1)

        self.create_home()

        # MESSAGES PAGE

        self.messages_page = ctk.CTkFrame(
            self.content,
            fg_color=BG
        )

        self.messages_page.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.messages_page.grid_columnconfigure(0, weight=1)
        self.messages_page.grid_rowconfigure(1, weight=1)

        self.create_messages()

        # SEARCH BAR

        self.create_search_bar()

        self.show_page("home")

    # ---------------- HOME PAGE ----------------

    def create_home(self):

        center = ctk.CTkFrame(
            self.home_page,
            fg_color=BG
        )

        center.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        center.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            center,
            text="YOUR PERSONAL AI ASSISTANT",
            text_color=CYAN,
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            )
        ).pack(pady=(30, 5))

        ctk.CTkLabel(
            center,
            text="How can I help you today?",
            text_color=WHITE,
            font=ctk.CTkFont(
                size=27,
                weight="bold"
            )
        ).pack(pady=5)

        ctk.CTkLabel(
            center,
            text="Ask anything or give me a command",
            text_color=MUTED,
            font=ctk.CTkFont(size=14)
        ).pack(pady=5)

        # HOLOGRAPHIC AI ORB

        self.orb = tk.Canvas(
            center,
            width=340,
            height=340,
            bg=BG,
            highlightthickness=0
        )

        self.orb.pack(pady=5)

        self.draw_orb()

        self.status_text = ctk.CTkLabel(
            center,
            text="●  JARVIS IS READY",
            text_color="#42DDA0",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            )
        )

        self.status_text.pack(pady=5)

        ctk.CTkLabel(
            center,
            text='Try saying "Open YouTube" or "Explain Artificial Intelligence"',
            text_color=MUTED,
            font=ctk.CTkFont(size=12)
        ).pack(pady=10)

    # ---------------- ORB DESIGN ----------------

    def draw_orb(self):

        canvas = self.orb
        canvas.delete("all")

        cx, cy = 170, 170

        # Outer atmospheric glow

        for radius, color in [
            (155, "#0A1428"),
            (145, "#0C1D38"),
            (135, "#102A4B"),
            (125, "#12365D")
        ]:

            canvas.create_oval(
                cx-radius, cy-radius,
                cx+radius, cy+radius,
                fill=color,
                outline=""
            )

        # Main holographic rings

        canvas.create_oval(
            43, 43, 297, 297,
            outline="#103B70",
            width=2
        )

        canvas.create_arc(
            48, 48, 292, 292,
            start=205,
            extent=130,
            style="arc",
            outline="#00CFFF",
            width=4
        )

        canvas.create_arc(
            48, 48, 292, 292,
            start=25,
            extent=115,
            style="arc",
            outline="#167FFF",
            width=4
        )

        canvas.create_oval(
            65, 65, 275, 275,
            outline="#1260A9",
            width=2
        )

        # Inner glass sphere

        canvas.create_oval(
            78, 78, 262, 262,
            fill="#07172D",
            outline="#087BCC",
            width=3
        )

        # Layered inner depth

        canvas.create_oval(
            88, 88, 252, 252,
            fill="#0A2040",
            outline="#105DA0",
            width=2
        )

        canvas.create_oval(
            101, 101, 239, 239,
            fill="#09182F",
            outline="#087FC4",
            width=2
        )

        # Reflective glass highlights

        canvas.create_arc(
            91, 91, 249, 249,
            start=55,
            extent=105,
            style="arc",
            outline="#20DFFF",
            width=3
        )

        canvas.create_arc(
            91, 91, 249, 249,
            start=230,
            extent=95,
            style="arc",
            outline="#1558AE",
            width=3
        )

        # Central energy core

        canvas.create_oval(
            119, 119, 221, 221,
            fill="#0C2C55",
            outline="#087DCE",
            width=2
        )

        canvas.create_oval(
            130, 130, 210, 210,
            fill="#0B3B72",
            outline="#159CEB",
            width=2
        )

        canvas.create_oval(
            145, 145, 195, 195,
            fill="#1266A8",
            outline="#39E7FF",
            width=2
        )

        # Bright central light

        canvas.create_oval(
            157, 157, 183, 183,
            fill="#8AF5FF",
            outline="#D4FFFF",
            width=2
        )

        canvas.create_oval(
            163, 163, 177, 177,
            fill="#FFFFFF",
            outline=""
        )

        # Energy rays

        rays = [
            (170, 113, 170, 135),
            (170, 205, 170, 227),
            (113, 170, 135, 170),
            (205, 170, 227, 170)
        ]

        for x1, y1, x2, y2 in rays:

            canvas.create_line(
                x1, y1, x2, y2,
                fill="#25DFFF",
                width=2
            )

        # Floating energy particles

        particles = [
            (52, 105, 3),
            (285, 105, 3),
            (65, 245, 2),
            (275, 250, 3),
            (170, 35, 3),
            (170, 305, 3),
            (105, 52, 2),
            (245, 285, 2),
            (285, 170, 2),
            (55, 175, 2)
        ]

        for x, y, radius in particles:

            canvas.create_oval(
                x-radius,
                y-radius,
                x+radius,
                y+radius,
                fill="#29DCFF",
                outline=""
            )

    # ---------------- MESSAGES PAGE ----------------

    def create_messages(self):

        ctk.CTkLabel(
            self.messages_page,
            text="Conversations",
            font=ctk.CTkFont(
                size=25,
                weight="bold"
            ),
            text_color=WHITE
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=20,
            pady=15
        )

        self.chat = ctk.CTkScrollableFrame(
            self.messages_page,
            fg_color=BG
        )

        self.chat.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=15,
            pady=10
        )

        self.chat.grid_columnconfigure(0, weight=1)

    def add_message(self, role, text):

        is_user = role == "user"

        frame = ctk.CTkFrame(
            self.chat,
            fg_color="#16375B" if is_user else PANEL,
            corner_radius=14
        )

        frame.grid(
            sticky="e" if is_user else "w",
            padx=15,
            pady=8
        )

        ctk.CTkLabel(
            frame,
            text="YOU" if is_user else "JARVIS",
            text_color=CYAN,
            font=ctk.CTkFont(
                size=11,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=14,
            pady=(10, 2)
        )

        ctk.CTkLabel(
            frame,
            text=text,
            text_color=WHITE,
            wraplength=680,
            justify="left",
            font=ctk.CTkFont(size=14)
        ).pack(
            anchor="w",
            padx=14,
            pady=(3, 12)
        )

        self.chat.after(
            100,
            lambda: self.chat._parent_canvas.yview_moveto(1.0)
        )

    # ---------------- SEARCH BAR ----------------

    def create_search_bar(self):

        bottom = ctk.CTkFrame(
            self,
            fg_color=PANEL,
            corner_radius=18
        )

        bottom.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=35,
            pady=(5, 20)
        )

        bottom.grid_columnconfigure(0, weight=1)

        self.entry = ctk.CTkEntry(
            bottom,
            placeholder_text="Ask Jarvis anything or type a command...",
            height=55,
            font=ctk.CTkFont(size=15),
            fg_color="#13243A",
            border_color="#244C70",
            text_color=WHITE,
            placeholder_text_color=MUTED,
            corner_radius=13
        )

        self.entry.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(12, 5),
            pady=12
        )

        self.entry.bind(
            "<Return>",
            lambda event: self.send_text()
        )

        self.mic_button = ctk.CTkButton(
            bottom,
            text="🎙",
            width=55,
            height=48,
            font=ctk.CTkFont(size=20),
            fg_color="#123F70",
            hover_color="#1767A8",
            command=self.listen
        )

        self.mic_button.grid(
            row=0,
            column=1,
            padx=5
        )

        self.send_button = ctk.CTkButton(
            bottom,
            text="➤",
            width=55,
            height=48,
            font=ctk.CTkFont(size=21),
            fg_color=BLUE,
            hover_color="#0067C9",
            command=self.send_text
        )

        self.send_button.grid(
            row=0,
            column=2,
            padx=(5, 12)
        )

    # ---------------- NAVIGATION ----------------

    def show_page(self, page):

        self.page = page

        if page == "home":

            self.home_page.tkraise()

            self.home_btn.configure(
                fg_color="#183B61"
            )

            self.message_btn.configure(
                fg_color="transparent"
            )

        else:

            self.messages_page.tkraise()

            self.message_btn.configure(
                fg_color="#183B61"
            )

            self.home_btn.configure(
                fg_color="transparent"
            )

    # ---------------- COMMAND PROCESSING ----------------

    def send_text(self):

        text = self.entry.get().strip()

        if not text or self.busy:
            return

        self.entry.delete(0, "end")

        self.process_text(text)

    def process_text(self, text):

        if self.busy:
            return

        self.add_message("user", text)

        self.show_page("messages")

        self.busy = True

        self.set_status("Thinking...")

        threading.Thread(
            target=self.process_command,
            args=(text,),
            daemon=True
        ).start()

    def process_command(self, text):

        try:

            kind = classify_command(text)

            if kind == "whatsapp":

                result = prepare_whatsapp_message(text)

                self.after(
                    0,
                    lambda: self.show_whatsapp_confirmation(result)
                )

            elif kind == "command":

                answer = handle_command(text)

                self.after(
                    0,
                    lambda: self.add_message("assistant", answer)
                )

                self.voice.speak(answer)

            else:

                answer = ask_ai(text)

                self.after(
                    0,
                    lambda: self.add_message("assistant", answer)
                )

                self.voice.speak(answer)

        except Exception as e:

            self.after(
                0,
                lambda: self.add_message(
                    "assistant",
                    f"Error: {e}"
                )
            )

        finally:

            self.busy = False

            self.set_status("Ready")

    # ---------------- WHATSAPP ----------------

    def show_whatsapp_confirmation(self, result):

        if not result.get("ok"):

            self.add_message(
                "assistant",
                result.get("message", "WhatsApp error.")
            )

            return

        self.pending_whatsapp = result

        self.add_message(
            "assistant",
            result["message"]
        )

        row = ctk.CTkFrame(
            self.chat,
            fg_color=PANEL,
            corner_radius=12
        )

        row.grid(
            sticky="w",
            padx=15,
            pady=10
        )

        ctk.CTkButton(
            row,
            text="Prepare message",
            command=self.prepare_message,
            fg_color=BLUE
        ).pack(
            side="left",
            padx=8,
            pady=8
        )

        ctk.CTkButton(
            row,
            text="Cancel",
            command=lambda: self.add_message(
                "assistant",
                "WhatsApp action cancelled."
            ),
            fg_color="#853B46"
        ).pack(
            side="left",
            padx=8,
            pady=8
        )

    def prepare_message(self):

        from assistant.whatsapp import type_message

        try:

            type_message(
                self.pending_whatsapp["message_text"]
            )

            self.add_message(
                "assistant",
                "Message prepared. Review it in WhatsApp before sending."
            )

            row = ctk.CTkFrame(
                self.chat,
                fg_color=PANEL
            )

            row.grid(
                sticky="w",
                padx=15,
                pady=10
            )

            ctk.CTkButton(
                row,
                text="Confirm and Send",
                fg_color="#168A54",
                command=self.send_whatsapp
            ).pack(
                side="left",
                padx=8,
                pady=8
            )

        except Exception as e:

            self.add_message(
                "assistant",
                f"Could not prepare message: {e}"
            )

    def send_whatsapp(self):

        from assistant.whatsapp import send_current_message

        try:

            send_current_message()

            self.add_message(
                "assistant",
                "Send action submitted. Check WhatsApp for delivery."
            )

        except Exception as e:

            self.add_message(
                "assistant",
                f"Could not send: {e}"
            )

    # ---------------- VOICE ----------------

    def listen(self):

        if self.busy:
            return

        self.mic_button.configure(
            state="disabled",
            text="..."
        )

        self.set_status("Listening...")

        self.voice.listen_once()

    def on_voice_text(self, text):

        def update():

            self.mic_button.configure(
                state="normal",
                text="🎙"
            )

            if text:

                self.process_text(text)

            else:

                self.add_message(
                    "assistant",
                    "I couldn't hear you clearly. Please try again."
                )

                self.set_status("Ready")

        self.after(0, update)

    # ---------------- STATUS ----------------

    def set_status(self, status):

        def update():

            if hasattr(self, "status_text"):

                self.status_text.configure(
                    text=f"●  {status.upper()}",
                    text_color=(
                        CYAN if status != "Ready"
                        else "#42DDA0"
                    )
                )

        try:
            self.after(0, update)
        except RuntimeError:
            pass


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    app = JarvisApp()
    app.mainloop()

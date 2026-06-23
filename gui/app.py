import customtkinter as ctk
from command.router import processCommand
from voice.listener import start_voice_listener

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class JarvisGUI:

    def __init__(self):

        self.root = ctk.CTk()

        self.root.title("Jarvis AI Assistant")
        self.root.geometry("800x600")

        self.chatbox = ctk.CTkTextbox(
            self.root,
            width=750,
            height=350
        )
        self.chatbox.pack(pady=10)

        self.entry = ctk.CTkEntry(
            self.root,
            width=500
        )
        self.entry.pack(pady=5)

        self.send_btn = ctk.CTkButton(
            self.root,
            text="Send",
            command=self.send_message
        )
        self.send_btn.pack(pady=5)

        # Start Voice Assistant
        start_voice_listener(self)

    def send_message(self):

        text = self.entry.get()

        if text.strip() == "":
            return

        self.chatbox.insert(
            "end",
            f"You: {text}\n"
        )

        self.entry.delete(0, "end")

        response = processCommand(text)

        if response:

            self.chatbox.insert(
                "end",
                f"Jarvis: {response}\n"
            )

    def run(self):

        self.root.mainloop()
import threading

from audio.stt import recognize_speech
from audio.tts import speak
from command.router import processCommand
from voice.wakeword import detect_wakeword


def start_voice_listener(gui):

    print("Voice Listener Started")

    def listen():

        while True:

            print("Waiting for wake word...")

            text = recognize_speech()

            if not text:
                continue

            print("Heard:", text)

            # Ignore everything except Jarvis
            if not detect_wakeword(text):
                continue

            print("Wake Word Detected!")

            speak("Yes, I am listening")

            gui.chatbox.insert(
                "end",
                "🎤 Wake Word Detected\n"
            )

            command = recognize_speech()

            if not command:
                continue

            gui.chatbox.insert(
                "end",
                f"You: {command}\n"
            )

            response = processCommand(command)

            if response:

                gui.chatbox.insert(
                    "end",
                    f"Jarvis: {response}\n"
                )

    threading.Thread(
        target=listen,
        daemon=True
    ).start()
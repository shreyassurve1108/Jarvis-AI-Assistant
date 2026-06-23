from gui.app import JarvisGUI
from audio.tts import speak

if __name__ == "__main__":

    speak("Welcome. How can I help you?")

    app = JarvisGUI()

    app.run()
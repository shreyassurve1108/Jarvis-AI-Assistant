import pyttsx3

engine = pyttsx3.init("sapi5")

voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)

def speak(text):

    print("=== SPEAK CALLED ===")
    print(text)

    engine.say(str(text))
    engine.runAndWait()

    print("=== SPEAK FINISHED ===")
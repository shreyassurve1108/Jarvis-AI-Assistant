import speech_recognition as sr
import sounddevice as sd
from scipy.io.wavfile import write


def record_audio(filename="command.wav", seconds=4):

    fs = 16000

    print("Listening...")

    audio = sd.rec(
        int(seconds * fs),
        samplerate=fs,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    write(filename, fs, audio)

    print("Recording saved")


def recognize_speech():

    r = sr.Recognizer()

    try:

        record_audio()

        with sr.AudioFile("command.wav") as source:
            audio = r.record(source)

        text = r.recognize_google(audio)

        print("Recognized:", text)

        return text

    except Exception as e:

        print("================================")
        print("Speech Error Type:", type(e))
        print("Speech Error:", repr(e))
        print("================================")

        return ""
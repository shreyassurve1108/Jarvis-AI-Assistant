import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from audio.stt import recognize_speech

print("Speak now...")

text = recognize_speech()

print("RESULT:", text)
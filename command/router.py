import webbrowser
import musiclibrary
import os
import pyautogui
import urllib.parse

from datetime import datetime

from ai.agent import aiProcess
from audio.tts import speak
from command.weather import get_weather
from database.notes import add_note, get_notes


websites = {
    "google": "https://google.com",
    "youtube": "https://youtube.com",
    "facebook": "https://facebook.com",
    "linkedin": "https://linkedin.com",
    "instagram": "https://instagram.com",
    "github": "https://github.com",
    "chatgpt": "https://chatgpt.com",
    "gmail": "https://mail.google.com",
    "whatsapp": "https://web.whatsapp.com",
    "amazon": "https://amazon.in",
    "flipkart": "https://flipkart.com"
}


def processCommand(c):

    command = c.lower().strip()

    # OPEN CHROME
    if "open chrome" in command:

        os.startfile(
            r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        )

        speak("Opening Chrome")

        return "Opening Chrome"

    # OPEN VS CODE
    elif "open vscode" in command or "open visual studio code" in command:

        os.startfile(
            r"C:\Users\HP\AppData\Local\Programs\Microsoft VS Code\Code.exe"
        )

        speak("Opening VS Code")

        return "Opening VS Code"

    # OPEN NOTEPAD
    elif "open notepad" in command:

        os.system("notepad")

        speak("Opening Notepad")

        return "Opening Notepad"

    # OPEN WEBSITES
    elif command.startswith("open"):

        site = command.replace("open", "").strip()

        if site in websites:

            webbrowser.open(websites[site])

            speak(f"Opening {site}")

            return f"Opening {site}"

        else:

            speak("Website not found")

            return "Website not found"

    # TIME
    elif "time" in command:

        current_time = datetime.now().strftime("%I:%M %p")

        speak(f"The time is {current_time}")

        return f"The time is {current_time}"

    # WEATHER
    elif "weather" in command:

        city = "Pune"

        response = get_weather(city)

        speak(response)

        return response

    # PLAY MUSIC
    elif command.startswith("play"):

        try:

            song = command.split(" ", 1)[1]

            if song in musiclibrary.music:

                link = musiclibrary.music[song]

                webbrowser.open(link)

                speak(f"Playing {song}")

                return f"Playing {song}"

            else:

                speak("Song not found")

                return "Song not found"

        except IndexError:

            speak("Please tell me which song to play")

            return "Please tell me which song to play"

    # SCREENSHOT
    elif "screenshot" in command:

        screenshot = pyautogui.screenshot()

        screenshot.save("screenshot.png")

        speak("Screenshot taken")

        return "Screenshot saved as screenshot.png"

    # GOOGLE SEARCH
    elif command.startswith("search"):

        query = command.replace("search", "").strip()

        if query:

            url = (
                "https://www.google.com/search?q="
                + urllib.parse.quote(query)
            )

            webbrowser.open(url)

            speak(f"Searching {query}")

            return f"Searching {query}"

        return "Please tell me what to search"

    # SAVE NOTE
    elif command.startswith("note"):

        note = command.replace(
            "note",
            ""
        ).strip()

        add_note(note)

        speak("Note saved")

        return "Note saved"

    # SHOW NOTES
    elif "show notes" in command:

        notes = get_notes()

        if not notes:

            return "No notes found"

        result = ""

        for n in notes:

            result += n[0] + "\n"

        speak("Showing notes")

        return result

    # GEMINI AI
    else:

        output = aiProcess(c)

        print("Jarvis:", output)

        speak(output)

        return output
def detect_wakeword(text):

    if not text:
        return False

    text = text.lower()

    wakewords = [
        "jarvis",
        "hey jarvis"
    ]

    return any(word in text for word in wakewords)
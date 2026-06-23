import os
from dotenv import load_dotenv
from google import genai

from database.memory import save_memory, get_last_conversations

load_dotenv()

client = genai.Client(
    api_key=os.getenv("")
)

def aiProcess(command):

    history = get_last_conversations()

    context = ""

    for user, assistant in reversed(history):
        context += f"User: {user}\nAssistant: {assistant}\n"

    prompt = f"""
You are Jarvis, a helpful AI assistant.
Give short and clear answers.

Previous Conversation:
{context}

User: {command}

Assistant:
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        answer = response.text

        save_memory(command, answer)

        return answer

    except Exception as e:

        print("Gemini Error:", e)

        return "Sorry, I am unable to process your request right now."
import os
import webbrowser
from datetime import datetime

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

client = Groq(api_key=api_key)

messages = [
    {
        "role": "system",
        "content": (
            "You are M.T.L., a helpful AI assistant created by ManishTechLab. "
            "Give clear, accurate, and friendly answers."
        ),
    }
]

print("🧪 M.T.L. AI Assistant")
print("Type 'exit' to quit.\n")


while True:
    user_input = input("You: ")
    command = user_input.lower().strip()

    if command == "exit":
        print("M.T.L.: Goodbye! 👋")
        break

    # Time command
    if command in {"time", "what time is it", "current time"}:
        current_time = datetime.now().strftime("%I:%M %p")
        print(f"M.T.L.: The current time is {current_time}.\n")
        continue

    # Date command
    if command in {"date", "what is today's date", "what's today's date"}:
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        print(f"M.T.L.: Today is {current_date}.\n")
        continue

    # Website commands
    websites = {
        "open youtube": "https://www.youtube.com",
        "open google": "https://www.google.com",
        "open github": "https://github.com",
    }

    if command in websites:
        website = websites[command]
        print(f"M.T.L.: Opening {command.replace('open ', '').title()}... 🌐\n")
        webbrowser.open(website)
        continue

    # Add user message to AI memory
    messages.append(
        {
            "role": "user",
            "content": user_input,
        }
    )

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
        )

        answer = response.choices[0].message.content

        messages.append(
            {
                "role": "assistant",
                "content": answer,
            }
        )

        print(f"M.T.L.: {answer}\n")

    except (OSError, RuntimeError, ValueError) as error:
        print(f"M.T.L.: Error: {error}\n")

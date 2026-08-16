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


def handle_local_command(command):
    """Handle commands that don't require the AI API."""

    # Exit
    if command in {"exit", "quit", "bye", "goodbye"}:
        return "exit"

    # Time
    time_keywords = {
        "time",
        "what time is it",
        "what's the time",
        "tell me the time",
        "current time",
        "what is the current time",
    }

    if command in time_keywords:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."

    # Date
    date_keywords = {
        "date",
        "what is today's date",
        "what's today's date",
        "whats today's date",
        "whats todays date",
        "what is todays date",
        "tell me the date",
        "tell me today's date",
        "tell me todays date",
        "today's date",
        "todays date",
        "what date is it",
        "what is the date today",
        "whats the date today",
    }

    if command in date_keywords:
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {current_date}."

    # Websites
    websites = {
        "youtube": "https://www.youtube.com",
        "google": "https://www.google.com",
        "github": "https://github.com",
    }

    for website_name, website_url in websites.items():
        if website_name in command and any(
            word in command for word in {"open", "launch", "visit", "take me", "go to"}
        ):
            webbrowser.open(website_url)
            return f"Opening {website_name.title()}... 🌐"

    return None


while True:
    user_input = input("You: ")
    command = user_input.lower().strip()

    local_response = handle_local_command(command)

    if local_response == "exit":
        print("M.T.L.: Goodbye! 👋")
        break

    if local_response:
        print(f"M.T.L.: {local_response}\n")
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

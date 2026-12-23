
import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Create chat session
chat = client.chats.create(model="gemini-3.5-flash-lite")

print("Gemini Chatbot Started!")
print("Type 'exit' or 'quit' to stop.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("Chatbot stopped.")
        break

    if not user_input:
        continue

    # Retry API call if server is busy
    for attempt in range(5):
        try:
            response = chat.send_message(user_input)

            print("AI:", response.text)
            break

        except errors.ServerError as e:
            print(f"Gemini server busy: {e}")

            if attempt < 4:
                wait_time = 2 ** (attempt + 1)
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
            else:
                print("Server unavailable. Try again later.")

        except errors.APIError as e:
            print(f"Gemini API error: {e}")
            break

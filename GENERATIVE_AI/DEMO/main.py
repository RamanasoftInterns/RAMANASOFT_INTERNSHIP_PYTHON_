import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError

# 1. Load environment variables from the .env file
load_dotenv()

# 2. Explicitly retrieve the API key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found! Please check your .env file.")

# 3. Initialize the client with the retrieved key
client = genai.Client(api_key=api_key)

def run_chatbot():
    # Create a chat session with optional system instructions
    chat = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction="You are a helpful, concise AI assistant."
        )
    )

    print("🤖 Gemini Chatbot started! Type 'exit' or 'quit' to stop.\n")

    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            if user_input.lower() in ["exit", "quit"]:
                print("Goodbye!")
                break

            # Send message and stream the response in real time
            print("Bot: ", end="", flush=True)
            response = chat.send_message_stream(user_input)
            
            for chunk in response:
                print(chunk.text, end="", flush=True)
            print("\n")

        except APIError as e:
            print(f"\n❌ API Error ({e.code}): {e.message}\n")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    run_chatbot()

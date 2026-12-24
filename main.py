import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Add it to your .env file.")

client = genai.Client(api_key=api_key)

question = input("Enter your question: ").strip()
if not question:
    print("No question entered.")
else:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
    )
    print("\n" + response.text)

    usage = response.usage_metadata
    if usage:
        print("\n----- Token Usage -----")
        print("Input Tokens:", usage.prompt_token_count)
        print("Output Tokens:", usage.candidates_token_count)
        print("Total Tokens:", usage.total_token_count)
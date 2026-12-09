import os  #to read file from environment variables
from dotenv import load_dotenv
from google import genai #api communicate
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_AI_KEY"))

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="say 'VS Code + Gemini Api is ready!' in english and Nepali.",
    config=types.GenerateContentConfig(
        temperature=0.2
    )
)
print(response.text)


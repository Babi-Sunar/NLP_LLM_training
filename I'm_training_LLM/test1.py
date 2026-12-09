import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_AI_KEY"))
NEWS_ARTICLE ="""butwal ra bhairahawa xetrama suchana prabridhi bidhyarthika lagi tin mahine byabaharik large language model (LLM) talim suru vayako xa. talim ma sahavagihaaru le python, vs code, rw gi,imi api prayog gari sanchalit samachar saramsha anubad rw samrachit deta nikalne ship siknexw."""

def summarize_nepali_news(article: str) -> str:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Summarize the following Nepali news: {article}",
        config=types.GenerateContentConfig(
            system_instruction =(
                "you are a nepali news editor, summarize the text into"
                "exactly 3 short bullet points in clear nepali"
            ),
            temperature=0.2
        )
    )
    return response.text

print(summarize_nepali_news(NEWS_ARTICLE))
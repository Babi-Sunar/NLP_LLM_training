# day2_lab1_classifier_solution.py  (Part 1 of 2 — Setup & Few-Shot Prompt)
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

TEST_TICKETS = [
    "Router ma red light blink bhairako chha, net chhaina.",
    "Double payment bhayo Khalti bata, refund kasari hunchha?",
    "Butwal Milanchowk area ma fiber available chha?",
    "Speed test garda 5 Mbps matra aayo, 100 Mbps plan ho.",
]

SYSTEM_PROMPT = (
    "Classify the telecom ticket into ONE label: OUTAGE, BILLING, or SALES.\n"
    "Output ONLY the single uppercase label word.\n\n"
    "Examples:\n"
    "Ticket: Bihana dekhi net chaleko chhaina, red light aako chha. -> OUTAGE\n"
    "Ticket: Esewa bata bill tirisake tara account suspended chha. -> BILLING\n"
    "Ticket: Naya ghar ma internet jodnu thiyo, package pathaunus. -> SALES"
)
# day2_lab1_classifier_solution.py  (Part 2 of 2 — Classifier Function & Main)

def classify_ticket(ticket_text: str) -> str:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Ticket: <ticket>{ticket_text}</ticket>",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.0,
            max_output_tokens=10,
        ),
    )
    return response.text.strip()


if __name__ == "__main__":
    for t in TEST_TICKETS:
        label = classify_ticket(t)
        print(f"[{label:<7}]  {t}")
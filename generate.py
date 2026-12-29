import os
import json
from dotenv import load_dotenv
from google import genai

def generate_questions(text,count=5):
    load_dotenv()
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    prompt = f"""Based on this exam material, generate {count} practice questions. Return only a JSON list, no other text. Each item must have exactly these keys:"topics","prompt","answer".Ignore exam logistics and instructions, only generate questions about the subject material.

        Materials:
        {text}

        """
    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = prompt,
    )
    return json.loads(response.text)










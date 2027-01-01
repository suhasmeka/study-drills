import os
from dotenv import load_dotenv


def ask_ai(prompt):
    """Send a text prompt to whichever provider has a key in .env."""
    load_dotenv()

    if os.getenv("GROQ_API_KEY"):  # Groq
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv("GROQ_API_KEY"), base_url="https://api.groq.com/openai/v1")
        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL"),
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content

    if os.getenv("OPENROUTER_API_KEY"):  # OpenRouter, use a model ending in :free
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv("OPENROUTER_API_KEY"), base_url="https://openrouter.ai/api/v1")
        response = client.chat.completions.create(
            model=os.getenv("OPENROUTER_MODEL"),
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content

    if os.getenv("GEMINI_API_KEY"):
        from google import genai
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite", contents=prompt
        )
        return response.text

    raise ValueError("No API key found in .env")

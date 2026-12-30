import os
import json
from dotenv import load_dotenv
from google import genai

def generate_questions(text, count):
    load_dotenv()
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    prompt = f"""You are a study question generator. Based ONLY on the academic subject material below, generate {count} practice questions matching the topics and difficulty, ranging from easy to hard, in a variety of formats (multiple choice, short answer, true/false).

STRICT RULES:
- Questions must be about the actual subject matter: concepts, formulas, calculations, definitions.
- NEVER ask about course logistics: grading percentages, exam dates, time limits, office hours, attendance, policies, instructions, professor names, or course codes.
- Ignore any syllabus, schedule, or administrative text completely. If the material mixes logistics and subject content, use only the subject content.
- Answers concise and accurate. Topics specific, not broad or vague.
- Use LaTeX for math, wrapped in \\( and \\).

Return ONLY a valid JSON list, no other text, no markdown fences. Each item must have exactly these keys:
"topics" (a single string, not a list), "prompt", "answer".

Material:
{text[:8000]}
"""
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    raw = response.text
    data = json.loads(raw[raw.find("["):raw.rfind("]") + 1])
    for q in data:
        if isinstance(q["topics"], list):
            q["topics"] = q["topics"][0]
    return data
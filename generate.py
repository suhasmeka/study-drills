import os
import re
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types
from providers import ask_ai


def fix_backslashes(raw):
    # keep \\ and \" as they are, double any backslash that's alone
    return re.sub(r'\\(["\\])|\\', lambda m: m.group(0) if m.group(1) else "\\\\", raw)


def generate_questions(text,count):
    prompt = f"""You are an expert tutor generating practice questions from study material. Generate exactly {count} practice questions.

WHAT TO ASK ABOUT:
- ONLY the academic subject matter: concepts, definitions, formulas, calculations, proofs, problem-solving, applications of the subject.
- Test real understanding. A student who studied this material should be able to answer; a student who only read the syllabus should not.
- Base questions on the topics, examples, and difficulty level found in the material.

WHAT TO NEVER ASK ABOUT:
- The course itself. Absolutely no questions about: grading percentages, grade scales or letter grade cutoffs, exam dates or weights, week-by-week schedule, credits or units, prerequisites, office hours, attendance, late policies, syllabus structure, course objectives, slide numbers, homework or quiz format, textbook info, professor names, or course codes.
- Ignore ALL syllabus, schedule, and administrative text in the material completely. Pretend it does not exist.
- If you run out of subject material, invent harder variations and new numbers for subject questions. Never fall back to course logistics.

DIFFICULTY:
- Mix difficulties across the set: roughly 1/3 easy (direct recall, definitions, one-step), 1/3 medium (multi-step, applying concepts), 1/3 hard (combining concepts, tricky cases, deeper reasoning).
- Shuffle the order so difficulty varies question to question, not sorted easy to hard.

FORMAT:
- Variety of formats: multiple choice (with 4 options labeled A-D, only one correct), short answer, true/false, and calculation problems.
- Make questions substantial, not one-liners. Calculation and problem-solving questions should give a full scenario with specific numbers/values to work with, requiring multiple steps. Conceptual questions should ask students to explain, justify, compare, or analyze, not just recall a definition. A good question takes at least a minute to answer.
- Many questions should be full word problems with a real-world scenario, like a related rates problem: "A ladder 10 ft long leans against a wall. The base slides away at 2 ft/s. How fast is the top sliding down when the base is 6 ft from the wall?" Give the setup, the numbers, and ask for a computed answer with units. Adapt scenarios to the subject.
- Never refer to an image, graph, or diagram in a question. Include all needed data in the question text itself.
- Answers concise and accurate. For multiple choice, answer is the correct letter plus brief explanation.
- "topics" must be a single specific string naming the subject topic, e.g. "Vector Operations" or "Span". Never a list, never generic like "General" or "Course Syllabus".
- Use LaTeX for all math, wrapped in \\( and \\). Example: \\( \\frac{{1}}{{2}} \\), \\( \\sqrt{{x^2+1}} \\), \\( \\begin{{pmatrix}} 1 & 2 \\\\ 3 & 4 \\end{{pmatrix}} \\).
- No duplicate or near-duplicate questions. Every question must be distinct.

OUTPUT:
- Return ONLY a valid JSON list. No other text, no markdown fences, no explanations outside the JSON.
- Each item has exactly these keys: "topics", "prompt", "answer".

        Materials:
        {text}

        """
    raw = ask_ai(prompt)
    raw = raw[raw.find("["):raw.rfind("]") + 1]
    raw = fix_backslashes(raw)
    data = json.loads(raw)
    for q in data:
        if isinstance(q["topics"], list):
            q["topics"] = q["topics"][0]
    return data

def generate_from_image(image_path, count):
    import base64
    from openai import OpenAI
    load_dotenv()

    if os.getenv("GROQ_API_KEY"):
        client = OpenAI(api_key=os.getenv("GROQ_API_KEY"), base_url="https://api.groq.com/openai/v1")
        model = os.getenv("GROQ_VISION_MODEL")
    else:
        client = OpenAI(api_key=os.getenv("OPENROUTER_API_KEY"), base_url="https://openrouter.ai/api/v1")
        model = os.getenv("OPENROUTER_VISION_MODEL")

    with open(image_path, "rb") as f:
        image = base64.b64encode(f.read()).decode()
    mime = "image/png" if image_path.endswith(".png") else "image/jpeg"
    prompt = f"Read these study notes. Generate {count} practice questions about the subject matter only. Use LaTeX for math wrapped in \\( and \\). Return ONLY a JSON list, each item with keys topics (single string), prompt, answer."

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{image}"}},
        ]}],
    )
    raw = response.choices[0].message.content
    raw = re.sub(r"<think>.*?</think>", "", raw, flags=re.DOTALL)
    raw = raw[raw.find("["):raw.rfind("]") + 1]
    data = json.loads(fix_backslashes(raw))
    for q in data:
        if isinstance(q["topics"], list):
            q["topics"] = q["topics"][0]
    return data

def generate_from_pdf(pdf_path, count):
    load_dotenv()
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    with open(pdf_path, "rb") as f:
        pdf_bytes = f.read()
    prompt = f"Read this document, handwritten or printed. Generate {count} practice questions about the subject matter only, never course logistics like grading or schedules. Mix easy, medium, hard. Substantial word problems where possible. Use LaTeX for math wrapped in \\( and \\). Return ONLY a JSON list, each item with keys topics (single string), prompt, answer."
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[
            types.Part.from_bytes(data=pdf_bytes, mime_type="application/pdf"),
            prompt,
        ],
    )
    raw = response.text
    raw = raw[raw.find("["):raw.rfind("]") + 1]
    raw = fix_backslashes(raw)
    data = json.loads(raw)
    for q in data:
        if isinstance(q["topics"], list):
            q["topics"] = q["topics"][0]
    return data
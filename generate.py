import os
import json
from dotenv import load_dotenv
from google import genai

def generate_questions(text,count):
    load_dotenv()
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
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
    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = prompt,
    )
    raw = response.text
    raw = raw[raw.find("["):raw.rfind("]") + 1]
    raw = raw.replace("\\", "\\\\").replace('\\\\"', '\\"')
    return json.loads(raw)
# Study Drills

Upload your lecture notes, past exams, or homework PDFs and get practice questions generated from your actual course material.

## Why I built this

When I was studying for my Math 19B final, I came up with a system: feed my midterms to an AI, have it generate practice problems in the same style, drill them, and keep track of what I missed and why (concept gap vs. dumb execution slip — it was usually the slip). It worked well enough that I went from bombing a mock final to getting an A.

The annoying part was that the whole thing lived in chat windows. Copy, paste, re-explain what I wanted every time. So over winter break I turned it into an actual tool. This was also my first real Python project outside of class, so I wrote everything myself and learned as I went — which means yes, there are commit messages in here where I clearly had no idea what I was doing yet.

## How it works

1. Upload one or more PDFs — lecture notes, old exams, homework, whatever
2. pypdf extracts the text
3. Gemini generates practice questions as JSON, matched to the topics and difficulty of your material
4. Questions show up in the browser with LaTeX rendering (MathJax) so the math doesn't look like alphabet soup

One thing I had to fix early: the AI kept generating questions about course logistics. "What percentage of your grade is the final?" Not helpful. The prompt now explicitly bans that stuff and only asks about the actual subject.

There's also a terminal version (`main.py`) from before I built the web UI — it quizzes you in the command line with topic filtering, shuffling, score tracking, and a list of what you missed at the end.

## Tech stack

- Python + Flask for the web UI
- pypdf for extracting text from PDFs
- Google Gemini API for question generation
- MathJax for rendering LaTeX

## Setup

```bash
git clone https://github.com/suhasmeka/study-drills.git
cd study-drills
pip install -r requirements.txt
```

You'll need a Gemini API key (free from Google AI Studio). Make a `.env` file:

```
GEMINI_API_KEY=your_key_here
```

Run the web app:

```bash
python app.py
```

Open http://127.0.0.1:5000, upload a PDF, pick how many questions you want.

Or the terminal quiz:

```bash
python main.py
```

## What I learned

Honestly most of it. JSON files, functions and splitting code across modules, reading PDFs, calling an API, writing prompts that actually get you what you want, and handling the fact that AI output randomly changes format on you (markdown fences appearing out of nowhere broke my parser exactly once before I made it defensive). Flask routing and file uploads were new too.

Still want to add: image uploads for handwritten notes, and tracking *why* you missed a question, not just that you missed it.

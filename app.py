import os
import uuid
from flask import Flask, request
from extract import extract_text
from generate import generate_questions, generate_from_image, generate_from_pdf

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <link rel="stylesheet" href="/static/style.css">
    <h1>Study Drills</h1>
    <p>Upload PDFs or photos of handwritten notes to generate practice questions.</p>
    <form action="/generate" method="post" enctype="multipart/form-data">
        <input type="file" name="pdf" multiple accept=".pdf,.jpg,.jpeg,.png">
        <input type="number" name="count" value="5" min="1" max="50">
        <button type="submit">Generate</button>
    </form>
    """

@app.route("/generate", methods=["POST"])
def generate():
    files = request.files.getlist("pdf")
    count = int(request.form["count"])
    questions = []
    all_text = ""
    for f in files:
        if not f or f.filename == "":
            continue
        name = f.filename.lower()
        if name.endswith(".pdf"):
            path = f"upload_{uuid.uuid4().hex}.pdf"
            f.save(path)
            text = extract_text(path)
            if text.strip():
                all_text += text + "\n"
            else:
                questions += generate_from_pdf(path, count)
            if os.path.exists(path):
                os.remove(path)
        elif name.endswith((".jpg", ".jpeg", ".png")):
            ext = ".png" if name.endswith(".png") else ".jpg"
            f.save("upload" + ext)
            questions += generate_from_image("upload" + ext, count)
            if os.path.exists("upload" + ext):
                os.remove("upload" + ext)
    if all_text.strip():
        questions += generate_questions(all_text, count)
    if not questions:
        return "<h1>No valid files uploaded</h1><a href='/'>Back</a>"
    html = """
    <link rel="stylesheet" href="/static/style.css?v=2">
    <script>
    window.MathJax = { tex: { inlineMath: [['\\\\(', '\\\\)'], ['$', '$']] } };
    </script>
    <script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
    <h1>Your Questions</h1>
    """
    for q in questions:
                html += f"""
        <div class="card">
            <div class="topic">{q['topics']}</div>
            <div>{q['prompt']}</div>
            <details>
                <summary>Show answer</summary>
                <p>{q['answer']}</p>
            </details>
        </div>
        """
    return html

if __name__ == "__main__":
    app.run(debug=True)
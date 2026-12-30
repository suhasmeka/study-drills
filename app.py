import os
from flask import Flask, request
from extract import extract_text
from generate import generate_questions

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Study Drills</h1>
    <form action="/generate" method="post" enctype="multipart/form-data">
        <input type="file" name="pdf" multiple>
        <input type="number" name="count" value="5">
        <button type="submit">Generate Questions</button>
    </form>
    """

@app.route("/generate", methods=["POST"])
def generate():
    pdfs = request.files.getlist("pdf")
    count = int(request.form["count"])
    all_text = ""
    for pdf in pdfs:
        if pdf.filename == "" or not pdf.filename.endswith(".pdf"):
            continue
        pdf.save("upload.pdf")
        all_text += extract_text("upload.pdf") + "\n"
        os.remove("upload.pdf")
    if not all_text:
        return "<h1>No valid PDF uploaded</h1>"
    questions = generate_questions(all_text, count)
    html = """
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
<h1>Your Questions</h1>
"""
    for q in questions:
        html += f"<p><b>{q['topics']}:</b> {q['prompt']}<br>Answer: {q['answer']}</p>"
    return html

if __name__ == "__main__":
    app.run(debug=True)
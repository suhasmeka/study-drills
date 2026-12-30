import os
from flask import Flask, request
from extract import extract_text
from generate import generate_questions, generate_from_image, generate_from_pdf

app = Flask(__name__)

@app.route("/")
def home():
    return """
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
            f.save("upload.pdf")
            text = extract_text("upload.pdf")
            if text.strip():
                all_text += text + "\n"
            else:
                questions += generate_from_pdf("upload.pdf", count)
            if os.path.exists("upload.pdf"):
                os.remove("upload.pdf")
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
    <script>
    window.MathJax = { tex: { inlineMath: [['\\\\(', '\\\\)']] } };
    </script>
    <script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
    <h1>Your Questions</h1>
    """
    for q in questions:
        html += f"<p><b>{q['topics']}:</b> {q['prompt']}<br>Answer: {q['answer']}</p>"
    html += "<a href='/'>Generate more</a>"
    return html

if __name__ == "__main__":
    app.run(debug=True)
from pypdf import PdfReader
reader = PdfReader("Midterm_1.pdf")
text = ""
for page in reader.pages:
    text += page.extract_text()
print(text)
print(len(text))

with open("extract.py", "w") as f:
    f.write(text)
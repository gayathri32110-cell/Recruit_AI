import fitz
def extract_pdf(pdf_path):
    doc=fitz.open(pdf_path)
    text=""
    for i in doc:
        text+=i.get_text()
    return text

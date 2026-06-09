import fitz
from docx import Document


def extract_pdf_text(file_path: str):

    doc = fitz.open(file_path)

    text = ""

    for page in doc:
        text += page.get_text()

    return text


def extract_docx_text(file_path: str):

    doc = Document(file_path)

    return "\n".join(
        para.text for para in doc.paragraphs
    )
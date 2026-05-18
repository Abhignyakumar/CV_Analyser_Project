from pypdf import PdfReader
from docx import Document


def extract_text_from_pdf(file_path: str) -> str:
    text = ""

    reader = PdfReader(file_path)

    for page in reader.pages:
        content = page.extract_text()

        if content:
            text += content

    return text


def extract_text_from_docx(file_path: str) -> str:
    text = ""

    document = Document(file_path)

    for para in document.paragraphs:
        text += para.text + "\n"

    return text
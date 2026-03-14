from PyPDF2 import PdfReader


def process_document(filepath):

    reader = PdfReader(filepath)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    sentences = text.split(".")

    summary = ".".join(sentences[:3])

    return summary
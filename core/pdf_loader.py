from pypdf import PdfReader


def load_pdf(file_path: str) -> str:
    """
    Reads a PDF file and extracts all text content.
    Returns extracted text as a single string.
    """
    reader = PdfReader(file_path)
    extracted_text = []

    for page in reader.pages:
        text = page.extract_text()
        if text:
            extracted_text.append(text)

    return "\n".join(extracted_text)

from io import BytesIO

from pypdf import PdfReader


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extract text from a PDF byte stream.
    Raises ValueError for unreadable/empty documents.
    """
    if not file_bytes:
        raise ValueError("Uploaded PDF is empty.")

    try:
        reader = PdfReader(BytesIO(file_bytes))
    except Exception as exc:
        raise ValueError("Could not read the PDF file.") from exc

    pages_text: list[str] = []
    for page in reader.pages:
        pages_text.append(page.extract_text() or "")

    full_text = "\n".join(pages_text).strip()
    if not full_text:
        raise ValueError("No readable text found in the PDF.")

    return full_text

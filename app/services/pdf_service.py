
import pymupdf


def extract_pdf_text(pdf_path):
    """Extract readable text from every page of a PDF."""

    pages = []

    with pymupdf.open(pdf_path) as document:
        for page_number, page in enumerate(document, start=1):

            text = page.get_text("text").strip()

            if text:
                pages.append({
                    "page": page_number,
                    "text": text
                })

    return pages




import fitz
from docx import Document
from pathlib import Path


def extract_text_from_pdf(file_path):
    """Extract text from all pages of a PDF."""

    try:
        extracted_text = []

        with fitz.open(file_path) as document:
            for page_number, page in enumerate(document, start=1):
                page_text = page.get_text()

                extracted_text.append(
                    f"\n--- Page {page_number} ---\n{page_text}"
                )

        return "\n".join(extracted_text).strip()

    except Exception as error:
        print("PDF extraction error:", error)
        return ""


def extract_text_from_docx(file_path):
    """Extract paragraphs and tables from a DOCX."""

    try:
        document = Document(file_path)
        extracted_text = []

        # Extract paragraphs
        for paragraph in document.paragraphs:
            if paragraph.text.strip():
                extracted_text.append(paragraph.text)

        # Extract tables
        for table in document.tables:
            for row in table.rows:
                row_text = [
                    cell.text.strip() for cell in row.cells
                ]

                extracted_text.append(" | ".join(row_text))

        return "\n".join(extracted_text).strip()

    except Exception as error:
        print("DOCX extraction error:", error)
        return ""


def extract_text(file_path):
    """Identify the file type and extract its text."""

    file_extension = Path(file_path).suffix.lower()

    if file_extension == ".pdf":
        return extract_text_from_pdf(file_path)

    elif file_extension == ".docx":
        return extract_text_from_docx(file_path)

    else:
        raise ValueError(
            "Unsupported file format. Please use PDF or DOCX."
        )

# Extract raw content from PDF
from pathlib import Path
from pypdf import PdfReader


def extract_pdf(file_path: str) -> list[dict]:
    path = Path(file_path)

    # Validate the file
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are currently supported.")

    reader = PdfReader(path)

    if reader.is_encrypted:
        raise ValueError("Encrypted PDFs are not currently supported.")

    pages = []

    # Extract text from each page
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        pages.append({
            "page_number": page_number,
            "text": text,
            "content_type": "text",
            "extraction_method": "pypdf",
            "bounding_box": None,
            "char_count": len(text),
            "status": "extracted" if text.strip() else "no_text"
        })

    return pages


# Test the extractor independently
if __name__ == "__main__":
    pages = extract_pdf("data/sample.pdf")

    print(f"Total pages: {len(pages)}")

    for page in pages:
        print(f"\n{'=' * 50}")
        print(f"Page: {page['page_number']}")
        print(f"Characters: {page['char_count']}")
        print(f"Status: {page['status']}")
        print(f"Method: {page['extraction_method']}")
        print(f"{'=' * 50}")
        print(page["text"][:500])

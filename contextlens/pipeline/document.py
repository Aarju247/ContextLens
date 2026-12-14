# Construct document representation and page mapping

from contextlens.pipeline.extractor import extract_pdf


def build_document(pages: list[dict]) -> dict:

    text_parts = []  #Stores text and page separators
    page_map = []     #Stores page metadata and offsets
    current_offset = 0      #Tracks the current document position
    separator = "\n\n"      #Separates consecutive pages

    for index, page in enumerate(pages):
        text = page["text"]

        # Calculate character offsets
        start_offset = current_offset
        end_offset = start_offset + len(text)

        # Store page metadata and mapping
        page_map.append({
            "page_number": page["page_number"],
            "start_offset": start_offset,
            "end_offset": end_offset,
            "char_count": len(text),
            "content_type": page["content_type"],
            "extraction_method": page["extraction_method"],
            "bounding_box": page["bounding_box"],
            "status": page["status"]
        })

        # Store extracted text
        text_parts.append(text)
        current_offset = end_offset

        # Add separator between pages
        if index < len(pages) - 1:
            text_parts.append(separator)
            current_offset += len(separator)

    # Combine all pages into a single document
    full_text = "".join(text_parts)

    return {
        "text": full_text,
        "page_map": page_map,
        "total_pages": len(pages),
        "total_characters": len(full_text)
    }


def verify_page_mapping(pages: list[dict], document: dict) -> bool:
    """Verify that page offsets recover the original extracted text."""

    if len(pages) != len(document["page_map"]):
        return False

    for original, mapped in zip(pages, document["page_map"]):

        start = mapped["start_offset"]
        end = mapped["end_offset"]

        recovered_text = document["text"][start:end]

        if original["page_number"] != mapped["page_number"]:
            return False

        if recovered_text != original["text"]:
            return False

    return True


# Test the document module independently
if __name__ == "__main__":

    pages = extract_pdf("data/sample.pdf")
    document = build_document(pages)

    print("=" * 60)
    print("CONTEXTLENS - DOCUMENT PROCESSING")
    print("=" * 60)

    print("Total pages:", document["total_pages"])
    print("Total characters:", document["total_characters"])

    print("\nPage Mapping:")

    for page in document["page_map"]:
        print(page)

    print("\nDocument Preview:")
    print(document["text"][:500])

    print("\nVerifying Page Mapping:")

    if verify_page_mapping(pages, document):
        print("All page mappings verified successfully!")
    else:
        raise ValueError("Page mapping verification failed.")

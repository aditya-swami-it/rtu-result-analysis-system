import fitz  # PyMuPDF


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extracts text from a PDF file.

    Args:
        file_path (str): Path to the PDF

    Returns:
        str: Extracted text
    """
    text = ""

    try:
        doc = fitz.open(file_path)

        for page_num, page in enumerate(doc, start=1):
            page_text = page.get_text()

            # Add page separator for clarity
            text += f"\n===== Page {page_num} =====\n"
            text += page_text

        doc.close()

    except Exception as e:
        print(f"❌ Error reading PDF: {e}")

    return text


def main():
    pdf_path = "data/sample.pdf"

    print("📄 Reading PDF...\n")

    extracted_text = extract_text_from_pdf(pdf_path)

    print("✅ Extraction Complete!\n")
    print("------ RAW TEXT OUTPUT ------\n")
    print(extracted_text)


if __name__ == "__main__":
    main()
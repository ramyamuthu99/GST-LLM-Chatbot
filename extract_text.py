
import fitz
import re
from pathlib import Path

# Folder containing original GST PDFs
PDF_FOLDER = Path("gst_data")

# Folder where cleaned text will be saved
OUTPUT_FOLDER = Path("cleaned_text")

OUTPUT_FOLDER.mkdir(exist_ok=True)


def clean_text(text):

    # Remove extra spaces
    text = re.sub(r"[ \t]+", " ", text)

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove unwanted spaces around newlines
    text = re.sub(r" *\n *", "\n", text)

    return text.strip()


# Find all PDF files
pdf_files = list(PDF_FOLDER.glob("*.pdf"))

if not pdf_files:
    print("No PDF files found in gst_data folder.")

else:
    for pdf_file in pdf_files:

        print(f"\nProcessing: {pdf_file.name}")

        pdf = fitz.open(pdf_file)

        for page_number, page in enumerate(pdf, start=1):

            # Extract text from each page
            raw_text = page.get_text("text")

            # Clean extracted text
            cleaned = clean_text(raw_text)

            # Save each page separately
            output_file = OUTPUT_FOLDER / (
                f"{pdf_file.stem}_page_{page_number}.txt"
            )

            output_file.write_text(
                cleaned,
                encoding="utf-8"
            )

        pdf.close()

        print(f"Completed: {pdf_file.name}")

print("\nPDF extraction and cleaning completed!")

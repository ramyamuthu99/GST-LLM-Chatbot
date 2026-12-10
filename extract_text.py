
import fitz
from pathlib import Path

# 1. Define the input and output folders
input_folder = Path("gst_data")
output_folder = Path("extracted_text")

# 2. Create output folder if it does not exist
output_folder.mkdir(exist_ok=True)

# 3. Find all PDF files inside gst_data
pdf_files = list(input_folder.glob("*.pdf"))

if not pdf_files:
    print("No PDF files found in the gst_data folder.")

else:
    # 4. Process each PDF file
    for pdf_file in pdf_files:

        print(f"\nReading: {pdf_file.name}")

        # Open the PDF
        document = fitz.open(pdf_file)

        extracted_content = []

        # 5. Read each page
        for page_number, page in enumerate(document, start=1):

            page_text = page.get_text("text")

            # Add page number and text
            if page_text.strip():
                extracted_content.append(
                    f"\n--- Page {page_number} ---\n{page_text}"
                )

        # 6. Save extracted text into a TXT file
        output_file = output_folder / f"{pdf_file.stem}.txt"

        with open(output_file, "w", encoding="utf-8") as file:
            file.write("\n".join(extracted_content))

        print(f"Saved: {output_file}")
        print(f"Total pages: {len(document)}")
        print(f"Pages containing text: {len(extracted_content)}")

        document.close()

    print("\nPDF text extraction completed!")

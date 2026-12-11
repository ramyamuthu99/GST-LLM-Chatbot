
import re
from pathlib import Path

# Folder containing extracted and cleaned PDF pages
INPUT_FOLDER = Path("cleaned_text")

# Output FAQ file
OUTPUT_FILE = INPUT_FOLDER / "gst_faqs_cleaned.txt"

# Find all FAQ page files
faq_files = list(INPUT_FOLDER.glob("*gst_faqs*page_*.txt"))

# Sort files in correct page order
def get_page_number(file):
    match = re.search(r"page_(\d+)", file.stem)
    return int(match.group(1)) if match else 0

faq_files = sorted(faq_files, key=get_page_number)

if not faq_files:
    print("No FAQ page files found!")
else:

    all_text = []

    for file in faq_files:

        print("Reading:", file.name)

        text = file.read_text(encoding="utf-8")

        # Remove page headings such as Page 1 of 47
        text = re.sub(
            r"Page\s+\d+\s+of\s+\d+",
            "",
            text,
            flags=re.IGNORECASE
        )

        # Remove repeated table headings
        text = re.sub(
            r"(?m)^\s*S\.\s*No\.\s*$",
            "",
            text
        )

        text = re.sub(
            r"(?m)^\s*Question\s*$",
            "",
            text
        )

        text = re.sub(
            r"(?m)^\s*Answer\s*$",
            "",
            text
        )

        all_text.append(text)

    # Join pages without losing content between pages
    combined_text = "\n".join(all_text)

 # Join words broken by hyphens across lines
combined_text = re.sub(r"-\s*\n\s*", "", combined_text)

# Remove unnecessary spaces
combined_text = re.sub(r"[ \t]+", " ", combined_text)

# Start each new FAQ question on a separate line
combined_text = re.sub(
    r"\s+(\d{1,2}\.\s+(?=(?:How|Where|Whether|Is|What|Can|I am|I have|I wish|Do|Which|Are|Why|When|Who|Will|Does|Should)\b))",
    r"\n\n\1",
    combined_text
)

# Keep headings on separate lines
combined_text = re.sub(
    r"\s+(FAQ on |FAQs on )",
    r"\n\n\1",
    combined_text
)

# Remove excessive blank lines
combined_text = re.sub(r"\n{3,}", "\n\n", combined_text)

combined_text = combined_text.strip()

# Save the cleaned FAQ content
OUTPUT_FILE.write_text(
    combined_text,
    encoding="utf-8"
)

print("\nFAQ cleaning completed!")
print(f"Output saved to: {OUTPUT_FILE}")

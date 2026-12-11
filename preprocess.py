
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. Input and output folders
input_folder = Path("extracted_text")
output_folder = Path("chunks")

# 2. Create output folder
output_folder.mkdir(exist_ok=True)

# 3. Configure the text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150,
    separators=["\n\n", "\n", " ", ""]
)

# 4. Read all extracted text files
text_files = list(input_folder.glob("*.txt"))

if not text_files:
    print("No text files found in extracted_text folder.")

else:
    all_chunks = []

    for text_file in text_files:

        print(f"\nProcessing: {text_file.name}")

        # Read the text file
        with open(text_file, "r", encoding="utf-8") as file:
            text = file.read()

        # Basic cleaning
        text = text.replace("\x00", " ")
        text = "\n".join(
            line.strip() for line in text.splitlines()
        )

        # Divide text into chunks
        chunks = text_splitter.split_text(text)

        # Save chunks separately
        for i, chunk in enumerate(chunks, start=1):

            all_chunks.append(chunk)

            chunk_file = output_folder / (
                f"{text_file.stem}_chunk_{i}.txt"
            )

            with open(chunk_file, "w", encoding="utf-8") as file:
                file.write(chunk)

        print(f"Chunks created: {len(chunks)}")

    print("\nText cleaning and chunking completed!")
    print(f"Total chunks created: {len(all_chunks)}")

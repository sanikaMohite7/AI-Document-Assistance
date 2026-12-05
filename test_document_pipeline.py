
from Backend.document_loader import extract_text
from Backend.text_cleaner import clean_text
from Backend.text_chunker import create_chunks


file_path = "sample_documents/sample.pdf"

# Step 1: Extract document text
raw_text = extract_text(file_path)

if not raw_text:
    print("No text extracted from the document.")
    raise SystemExit

# Step 2: Clean extracted text
cleaned_text = clean_text(raw_text)

# Step 3: Create chunks
chunks = create_chunks(
    cleaned_text,
    chunk_size=100,
    overlap=20
)

# Step 4: Display results
print("Document processing completed!")

print("\nTotal characters:", len(cleaned_text))
print("Total words:", len(cleaned_text.split()))
print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\n--- CHUNK {index} ---")
    print(chunk)

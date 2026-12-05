from Backend.document_loader import extract_text

file_path = "sample_documents/sample.pdf"

text = extract_text(file_path)

if text:
    print("Text extracted successfully!")
    print("\nExtracted content:")
    print(text)
else:
    print("No text found in the document.")
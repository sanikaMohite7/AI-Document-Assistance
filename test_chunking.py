
from Backend.text_cleaner import clean_text
from Backend.text_chunker import create_chunks


sample_text = """
   Artificial    Intelligence is an exciting field.


Machine Learning is a part of Artificial Intelligence.
It helps computers learn from data.
Python is widely used for AI development.
Natural Language Processing helps computers
understand human language.
"""

# Step 1: Clean text
cleaned_text = clean_text(sample_text)

print("CLEANED TEXT:")
print(cleaned_text)

# Step 2: Create chunks
chunks = create_chunks(
    cleaned_text,
    chunk_size=10,
    overlap=2
)

# Step 3: Display chunks
print("\nTOTAL CHUNKS:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\nCHUNK {index}:")
    print(chunk)

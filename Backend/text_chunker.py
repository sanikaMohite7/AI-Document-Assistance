
def create_chunks(text, chunk_size=100, overlap=20):
    """
    Divide text into overlapping word-based chunks.

    Args:
        text (str): Cleaned document text.
        chunk_size (int): Maximum words per chunk.
        overlap (int): Words repeated between chunks.

    Returns:
        list: List of text chunks.
    """

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk size."
        )

    words = text.split()

    chunks = []
    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk_words = words[start:end]

        chunk = " ".join(chunk_words)

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks

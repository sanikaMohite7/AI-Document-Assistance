
import re


def clean_text(text):
    """
    Clean extracted document text.

    Args:
        text (str): Raw extracted text.

    Returns:
        str: Cleaned text.
    """

    # Replace multiple spaces or tabs with one space
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces at the beginning and end of lines
    text = "\n".join(
        line.strip() for line in text.splitlines()
    )

    # Replace multiple blank lines with one newline
    text = re.sub(r"\n{2,}", "\n", text)

    return text.strip()

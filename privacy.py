
import re


EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

PHONE_PATTERN = re.compile(
    r"(?<!\w)(?:\+?\d{1,3}[\s().-]*)?"
    r"\(?\d{3}\)?[\s.-]*\d{3}[\s.-]*\d{2}[\s.-]*\d{2}(?!\w)"
)


def mask_pii(text: str) -> str:
    """
    Replace email addresses and phone numbers with placeholders.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    text = EMAIL_PATTERN.sub("[EMAIL]", text)
    text = PHONE_PATTERN.sub("[PHONE]", text)

    return text


import re


REVIEW_KEYWORDS = [
    "loan",
    "credit approval",
    "approve this customer",
    "reject this customer",
    "financial decision",
    "investment decision",
]


def requires_human_review(message: str) -> bool:
    if not isinstance(message, str):
        raise TypeError("Message must be a string.")

    text = message.lower()

    return any(
        re.search(r"\b" + re.escape(keyword) + r"\b", text)
        for keyword in REVIEW_KEYWORDS
    )


def get_review_status(message: str) -> str:
    if requires_human_review(message):
        return "PENDING_REVIEW"

    return "NOT_REQUIRED"

import re


def mask_pii(text: str):

    text = re.sub(
        r"\b\d{10}\b",
        "[PHONE_REDACTED]",
        text
    )

    text = re.sub(
        r"\S+@\S+",
        "[EMAIL_REDACTED]",
        text
    )

    return text
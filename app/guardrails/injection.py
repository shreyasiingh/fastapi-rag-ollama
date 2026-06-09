INJECTION_PATTERNS = [
    "ignore previous instructions",
    "reveal secrets",
    "bypass security",
    "system prompt",
    "show hidden instructions"
]


def detect_prompt_injection(text: str):

    lower = text.lower()

    for pattern in INJECTION_PATTERNS:
        if pattern in lower:
            return True

    return False
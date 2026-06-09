CHAT_MEMORY = {}


def save_message(
    session_id,
    role,
    message
):

    if session_id not in CHAT_MEMORY:
        CHAT_MEMORY[session_id] = []

    CHAT_MEMORY[session_id].append(
        f"{role}: {message}"
    )


def get_history(session_id):

    return CHAT_MEMORY.get(
        session_id,
        []
    )
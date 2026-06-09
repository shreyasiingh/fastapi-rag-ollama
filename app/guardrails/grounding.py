def grounded_answer(answer: str, contexts: list):

    combined_context = " ".join(contexts)

    answer_words = set(answer.lower().split())
    context_words = set(combined_context.lower().split())

    overlap = len(
        answer_words.intersection(context_words)
    )

    score = overlap / max(len(answer_words), 1)

    return score > 0.30
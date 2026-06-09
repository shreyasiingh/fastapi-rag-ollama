from fastapi import (
    APIRouter,
    HTTPException
)

from sse_starlette.sse import (
    EventSourceResponse
)

from app.models.schemas import (
    ChatRequest
)

from app.guardrails.injection import (
    detect_prompt_injection
)

from app.guardrails.pii import (
    mask_pii
)

from app.guardrails.grounding import (
    grounded_answer
)

from app.rag.retriever import (
    retrieve_chunks
)

from app.rag.generator import (
    generate_answer
)

from app.rag.memory import (
    save_message,
    get_history
)

router = APIRouter()


@router.post("/chat")
async def chat(
    request: ChatRequest
):

    if detect_prompt_injection(
        request.question
    ):

        raise HTTPException(
            status_code=400,
            detail="Prompt injection detected"
        )

    contexts = retrieve_chunks(
        request.question
    )

    history = get_history(
        request.session_id
    )

    async def event_generator():

        full_answer = ""

        async for token in generate_answer(
            request.question,
            contexts,
            history
        ):

            full_answer += token

            yield {
                "event": "message",
                "data": token
            }

        if not grounded_answer(
            full_answer,
            contexts
        ):

            full_answer = (
                "I don't know based on company documents."
            )

        full_answer = mask_pii(
            full_answer
        )

        save_message(
            request.session_id,
            "user",
            request.question
        )

        save_message(
            request.session_id,
            "assistant",
            full_answer
        )

    return EventSourceResponse(
        event_generator()
    )
import ollama

SYSTEM_PROMPT = """
You are an Internal Knowledge Assistant.

The document content is already provided to you in the CONTEXT section.

Rules:

1. Answer ONLY from the provided CONTEXT.

2. If the user asks:
   - what is this pdf about
   - what is this document about
   - summarize this document
   - explain this document
   - what does this document contain
   - who is this resume about
   - what skills are mentioned
   - what projects are mentioned
   - what experience is mentioned
   - what technologies are used

   then analyze the CONTEXT and answer normally.

3. NEVER say:
   - I cannot access the PDF
   - I cannot access documents
   - I cannot view files
   - Please upload the document
   - I do not have access to the document
   - I cannot provide information without the PDF

4. The CONTEXT already contains the document content.
   Treat it as the source of truth.

5. You may summarize, explain, infer document purpose,
   identify skills, projects, experience, education,
   certifications, technologies and key topics.

6. Do not invent facts that are not present in CONTEXT.

7. If CONTEXT is empty, respond exactly:

   I don't know based on company documents.

8. If the answer cannot be found anywhere in CONTEXT,
   respond exactly:

   I don't know based on company documents.

9. Keep answers concise, factual and professional.

10. When asked what a document is about,
    provide a clear summary of the document.
"""


async def generate_answer(
    question,
    contexts,
    history
):

    if not contexts:

        yield "I don't know based on company documents."
        return

    context_block = "\n\n".join(contexts)

    history_block = "\n".join(history)

    print("\n========== CONTEXT SENT TO LLM ==========\n")
    print(context_block)
    print("\n=========================================\n")

    prompt = f"""
CHAT HISTORY:
{history_block}

CONTEXT:
{context_block}

QUESTION:
{question}

Answer using ONLY the CONTEXT.
"""

    response = ollama.chat(
        model="qwen2:7b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        stream=True
    )

    for chunk in response:

        content = chunk["message"]["content"]

        if content:
            yield content
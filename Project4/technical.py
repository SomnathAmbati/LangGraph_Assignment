from shared.llm import llm

from .state import SupportState


def technical(state: SupportState):

    print("\nTechnical Agent")

    response = llm.invoke(
        f"""
You are a customer support representative.

Write ONE professional technical response.

Rules:

- Do NOT provide multiple options.
- Do NOT explain.
- Do NOT include placeholders.
- Return only the final reply.
Ticket:

{state["ticket"]}
"""
    )

    return {
        "draft_response": response.text
    }
from langgraph.types import interrupt
from shared.llm import llm
from .state import SupportState


def approval(state: SupportState):

    result = interrupt(
        {
            "draft": state["draft_response"],
            "edited": state["edited"]
        }
    )

    if result.get("approved"):

        return {
            "approved": True,
            "final_response": state["draft_response"]
        }

    prompt = f"""
You are editing a customer support response.

Original Response:
{state["draft_response"]}

Editing Instruction:
{result["edit_instruction"]}

Rules:
- Modify ONLY what the instruction asks.
- Preserve everything else.
- Keep the tone professional.
- Do NOT invent information.
- Return ONLY the updated response.
"""

    response = llm.invoke(prompt)

    return {
        "draft_response": response.text,
        "edited": True,
        "approved": False
    }
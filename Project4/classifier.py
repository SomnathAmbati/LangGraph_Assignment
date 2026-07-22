from shared.llm import llm

from .state import SupportState


prompt = """
You are a customer support classifier.

Classify the ticket into ONLY one category.

Categories:

billing

technical

refund

Return ONLY the category.

Ticket:

{ticket}
"""


def classifier(state: SupportState):

    print("\nClassifying Ticket...")

    response = llm.invoke(
        prompt.format(
            ticket=state["ticket"]
        )
    )

    text = response.text.lower()

    if "billing" in text:
        category = "billing"

    elif "technical" in text:
        category = "technical"

    else:
        category = "refund"

    print(category)

    return {
        "category": category
    }
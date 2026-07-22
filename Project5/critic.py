from shared.llm import llm
from .state import WritingState


def critic(state: WritingState):

    print("\n========================")
    print("Critic Agent")
    print("========================")

    response = llm.invoke(
        f"""
You are a senior technical editor reviewing an article.

Current Revision: {state["revision"]}

Article:
{state["draft"]}

Rules:
- If the revision number is less than 2, DO NOT approve.
- Instead, provide 3-5 clear improvement suggestions.
- Each suggestion must be a bullet point starting with '-'.
- After revision 2, approve only if the article is high quality.
- If approving, return ONLY:
APPROVED
"""
    )

    review = response.text.strip()

    if state["revision"] < 2:
        approved = False
    else:
        approved = review.upper().startswith("APPROVED")

    if approved:
        print("\n✅ Article Approved.")
    else:
        print("\n❌ Needs Revision")
        print("\nFeedback:")
        print(review)

    return {
        "feedback": review,
        "approved": approved
    }
from shared.llm import llm

from .state import WritingState


def writer(state: WritingState):

    print("\n========================")
    print(f"Writer Agent (Revision {state['revision']+1})")
    print("========================")

    if state["revision"] == 0:

        prompt = f"""
You are a professional content writer.

Write a well-structured article on the following topic.

Topic:
{state["topic"]}

Requirements:
- Clear introduction
- Informative body
- Strong conclusion
- Around 300-400 words

Return ONLY the article.
"""

    else:

        prompt = f"""
You are a professional content writer.

Revise the article using the review feedback.

Topic:
{state["topic"]}

Current Draft:
{state["draft"]}

Reviewer Feedback:
{state["feedback"]}

Rules:
- Address every feedback point.
- Keep the article natural.
- Do not remove good content.
- Improve clarity and flow.

Return ONLY the revised article.
"""

    response = llm.invoke(prompt)

    print(response.text)

    return {

        "draft": response.text,

        "revision": state["revision"] + 1

    }
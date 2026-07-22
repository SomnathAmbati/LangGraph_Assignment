from shared.llm import llm
from .state import PlanExecuteState


execution_prompt = """
You are executing one step from a larger plan.

Goal:
{goal}

Current Step:
{step}

Provide the result of completing ONLY this step.
"""


def get_text(response):
    """Extract plain text from Gemini response."""

    if isinstance(response.content, str):
        return response.content

    if isinstance(response.content, list):
        return "".join(
            block.get("text", "")
            if isinstance(block, dict)
            else str(block)
            for block in response.content
        )

    return str(response.content)


def executor(state: PlanExecuteState):

    # No remaining work
    if not state["plan"]:
        return {
            "final_answer": "Plan completed successfully."
        }

    # Execute the first remaining step
    current = state["plan"][0]

    # --------------------------------------------------
    # Simulate ONE failure on the SECOND executed step
    # --------------------------------------------------
    if (
        len(state["completed_steps"]) == 1
        and not state["failure_simulated"]
    ):

        print(f"\n❌ Simulated Failure: {current}")

        return {
            "failed": True,
            "failed_step": current,
            "failure_simulated": True
        }

    prompt = execution_prompt.format(
        goal=state["goal"],
        step=current
    )

    try:

        response = llm.invoke(prompt)

        answer = get_text(response)

        completed = state["completed_steps"]

        if current not in completed:
            completed = completed + [current]

        # Remove executed step from remaining plan
        remaining_plan = state["plan"][1:]

        final_answer = ""

        if not remaining_plan:

            summary_prompt = f"""
        You are an expert assistant.

        Goal:
        {state["goal"]}

        The following steps have been completed successfully:

        {chr(10).join("- " + step for step in completed)}

        Generate a polished, user-friendly final response that fulfills the original goal.

        Do NOT mention that these were execution steps.
        Present the final result naturally.
        """

            summary = llm.invoke(summary_prompt)

            final_answer = get_text(summary)

        return {
            "plan": remaining_plan,
            "current_step": current,
            "completed_steps": completed,
            "failed": False,
            "failed_step": "",
            "failure_simulated": state["failure_simulated"],
            "final_answer": final_answer
        }

    except Exception as e:

        print(f"\nExecution Error: {e}")

        return {
            "failed": True,
            "failed_step": current,
            "failure_simulated": state["failure_simulated"]
        }
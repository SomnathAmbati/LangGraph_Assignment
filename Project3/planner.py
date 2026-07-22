import re

from shared.llm import llm
from .state import PlanExecuteState


planner_prompt = """
You are an expert planner.

Create a high-level execution plan.

Rules:
- Generate ONLY 3–6 executable steps.
- Each step should be one major task.
- Do NOT split tasks into morning/afternoon/evening.
- Keep each step to one sentence.

IMPORTANT:

If Completed Steps is NOT empty:

- Those steps are ALREADY DONE.
- DO NOT include them again.
- ONLY generate the remaining steps beginning from the failed step.

Goal:
{goal}

Completed Steps:
{completed}

Failed Step:
{failed}

Return ONLY the remaining numbered steps.
"""


def planner(state: PlanExecuteState):

    if state["failed"]:
        print("\n🔄 Replanning...")
    else:
        print("\n📝 Creating Initial Plan...")

    prompt = planner_prompt.format(
        goal=state["goal"],
        completed="\n".join(state["completed_steps"]),
        failed=state["failed_step"]
    )

    response = llm.invoke(prompt)

    # Convert Gemini response to plain text
    if isinstance(response.content, list):
        text = "".join(
            block.get("text", "")
            if isinstance(block, dict)
            else str(block)
            for block in response.content
        )
    else:
        text = response.content

    
    plan = []

    for line in text.splitlines():
        line = line.strip()

        if re.match(r"^\d+\.", line):
            step = re.sub(r"^\d+\.\s*", "", line)
            plan.append(step)

    return {
        "plan": plan,
        "completed_steps": list(state["completed_steps"]),
        "current_step": "",
        "failed": False,
        "failed_step": "",
        "failure_simulated": state["failure_simulated"],
        "final_answer": state["final_answer"]
    }
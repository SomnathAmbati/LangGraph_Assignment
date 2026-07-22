from typing import List
from typing_extensions import TypedDict


class PlanExecuteState(TypedDict):
    goal: str
    plan: List[str]
    completed_steps: List[str]
    current_step: str
    failed_step: str
    final_answer: str
    failed: bool
    failure_simulated: bool    
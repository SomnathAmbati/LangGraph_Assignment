from langgraph.graph import StateGraph, START, END

from shared.memory import memory

from .state import PlanExecuteState
from .planner import planner
from .executor import executor


builder = StateGraph(
    PlanExecuteState
)

builder.add_node(
    "planner",
    planner
)

builder.add_node(
    "executor",
    executor
)


builder.add_edge(
    START,
    "planner"
)

builder.add_edge(
    "planner",
    "executor"
)


def should_continue(state: PlanExecuteState):

    if state["failed"]:
        return "planner"

    if not state["plan"]:
        return END

    return "executor"


builder.add_conditional_edges(
    "executor",
    should_continue,
    {
        "planner": "planner",
        "executor": "executor",
        END: END,
    }
)

graph = builder.compile(
    checkpointer=memory
)
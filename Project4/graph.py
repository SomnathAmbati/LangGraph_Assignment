from langgraph.graph import START
from langgraph.graph import END
from langgraph.graph import StateGraph

from shared.memory import memory

from .state import SupportState

from .classifier import classifier

from .billing import billing

from .technical import technical

from .refund import refund

from .approval import approval


def after_approval(state: SupportState):

    if state.get("approved", False):
        return END

    return "approval"

builder = StateGraph(
    SupportState
)

builder.add_node(
    "classifier",
    classifier
)

builder.add_node(
    "billing",
    billing
)

builder.add_node(
    "technical",
    technical
)

builder.add_node(
    "refund",
    refund
)

builder.add_node(
    "approval",
    approval
)


builder.add_edge(
    START,
    "classifier"
)


def route(state):

    return state["category"]


builder.add_conditional_edges(
    "classifier",
    route,
    {
        "billing": "billing",
        "technical": "technical",
        "refund": "refund"
    }
)

builder.add_conditional_edges(
    "approval",
    after_approval,
    {
        "approval": "approval",
        END: END
    }
)

builder.add_edge(
    "billing",
    "approval"
)

builder.add_edge(
    "technical",
    "approval"
)

builder.add_edge(
    "refund",
    "approval"
)


graph = builder.compile(
    checkpointer=memory
)
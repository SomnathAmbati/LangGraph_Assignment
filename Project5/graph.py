from langgraph.graph import StateGraph, START, END

from shared.memory import memory

from .state import WritingState

from .supervisor import supervisor
from .writer import writer
from .critic import critic


builder = StateGraph(WritingState)


# -----------------------
# Nodes
# -----------------------

builder.add_node(
    "supervisor",
    supervisor
)

builder.add_node(
    "writer",
    writer
)

builder.add_node(
    "critic",
    critic
)


# -----------------------
# Edges
# -----------------------

builder.add_edge(
    START,
    "supervisor"
)

builder.add_edge(
    "supervisor",
    "writer"
)

builder.add_edge(
    "writer",
    "critic"
)


# -----------------------
# Conditional Routing
# -----------------------

def review_router(state: WritingState):

    if state["approved"]:
        return "approved"

    return "rewrite"


builder.add_conditional_edges(
    "critic",
    review_router,
    {
        "approved": END,
        "rewrite": "writer"
    }
)


graph = builder.compile(
    checkpointer=memory
)
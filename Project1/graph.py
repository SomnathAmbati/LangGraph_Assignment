from langgraph.graph import StateGraph, START, END

from shared.state import State
from shared.llm import llm
from shared.memory import memory


# -----------------------------
# Chatbot Node
# -----------------------------
def chatbot(state: State):
    response = llm.invoke(state["messages"])

    return {
        "messages": [response]
    }


# -----------------------------
# Build Graph
# -----------------------------
builder = StateGraph(State)

builder.add_node("chatbot", chatbot)

builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)

graph = builder.compile(
    checkpointer=memory
)
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

from shared.llm import llm
from shared.memory import memory
from shared.state import State
from .tools import tools


# Bind tools to Gemini
llm_with_tools = llm.bind_tools(tools)


def chatbot(state: State):
    """
    Agent node.
    Gemini decides whether to answer directly
    or call a tool.
    """

    response = llm_with_tools.invoke(state["messages"])

    return {
        "messages": [response]
    }


builder = StateGraph(State)

builder.add_node("chatbot", chatbot)

builder.add_node(
    "tools",
    ToolNode(tools)
)

builder.add_edge(
    START,
    "chatbot"
)

builder.add_conditional_edges(
    "chatbot",
    tools_condition,
)

builder.add_edge(
    "tools",
    "chatbot"
)

builder.add_edge(
    "chatbot",
    END
)

graph = builder.compile(
    checkpointer=memory
)
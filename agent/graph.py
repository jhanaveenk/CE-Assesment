from langgraph.graph import StateGraph, END
from .state import AgentState
from .nodes import intent_node, tool_node, synthesis_node

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("intent", intent_node)
    graph.add_node("tool", tool_node)
    graph.add_node("synthesis", synthesis_node)

    graph.set_entry_point("intent")
    graph.add_edge("intent", "tool")
    graph.add_edge("tool", "synthesis")
    graph.add_edge("synthesis", END)

    return graph.compile()

agent = build_graph()
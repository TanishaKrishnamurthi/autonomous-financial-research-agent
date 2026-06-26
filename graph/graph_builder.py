from langgraph.graph import StateGraph, START, END
from memory.retrieve_memory_agent import retrieve_memory_agent
from graph.state import AgentState
from graph.nodes import (
    planner_node,
    executor_node,
    evaluator_node,
    revision_node,
    report_node,
    symbol_node,
    save_report_node,
    save_memory_node,
    retrieve_memory_node,
    multi_symbol_node,
    multi_executor_node,
    multi_report_node
)
def route_after_evaluation(state):

    if state["evaluation"]["status"] == "PASS":
        return "report"

    if state.get("retry_count", 0) >= 3:
        return "report"

    return "revision"
    

# Create graph
builder = StateGraph(AgentState)

def route_after_memory(state):

    if state["memory_found"]:
        return "__end__"

    return "planner"

def route_query(state):

    query = state["query"].lower()

    if (
        "compare" in query
        or "vs" in query
        or " and " in query
        or "," in query
    ):
        return "multi_symbol"

    return "symbol"

# Add nodes
builder.add_node("planner", planner_node)
builder.add_node("executor", executor_node)
builder.add_node("report", report_node)
builder.add_node("evaluator", evaluator_node)
builder.add_node("revision",revision_node)
builder.add_node("symbol", symbol_node)
builder.add_node("save_report",save_report_node)
builder.add_node("save_memory",save_memory_node)
builder.add_node("retrieve_memory",retrieve_memory_node)
builder.add_conditional_edges("retrieve_memory",route_after_memory)
builder.add_node("multi_symbol",multi_symbol_node)
builder.add_node("multi_executor",multi_executor_node)
builder.add_node("multi_report",multi_report_node)

# Define flow
builder.add_conditional_edges(
    START,
    route_query,
    {
        "symbol": "symbol",
        "multi_symbol": "multi_symbol"
    }
)
builder.add_edge("symbol","retrieve_memory")
builder.add_edge("planner", "executor")
builder.add_edge("executor", "evaluator")
builder.add_conditional_edges("evaluator",route_after_evaluation)
builder.add_edge("revision", "executor")
builder.add_edge("report", "save_report")
builder.add_edge("save_report","save_memory")
builder.add_edge(
    "multi_symbol",
    "multi_executor"
)

builder.add_edge(
    "multi_executor",
    "multi_report"
)

builder.add_edge(
    "multi_report",
    END
)
builder.add_edge("save_memory",END)

# Compile graph
graph = builder.compile()
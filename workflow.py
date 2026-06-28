"""
Task 1: LangGraph Workflow Design for the Customer Support Automation System.

Graph topology
--------------
START
  └─► classify_intent
        └─► retrieve_context
              └─► [conditional] route_query
                    ├─► sales_agent ──────────────────────┐
                    ├─► technical_agent ──────────────────┤
                    ├─► billing_agent ────────────────────┤
                    ├─► account_agent ────────────────────┤
                    └─► memory_agent ─────────────────────┤
                                                          ▼
                                               check_approval_required
                                                 └─► [conditional] route_approval
                                                       ├─► human_approval_node ──┐
                                                       └─► (skip) ───────────────┤
                                                                                 ▼
                                                                          supervisor_node
                                                                                 └─► generate_final_response
                                                                                           └─► END
"""

from langgraph.graph import StateGraph, END
from state import CustomerSupportState
from nodes import (
    classify_intent,
    retrieve_context,
    route_query,
    sales_agent,
    technical_agent,
    billing_agent,
    account_agent,
    memory_agent,
    check_approval_required,
    route_approval,
    human_approval_node,
    supervisor_node,
    generate_final_response,
)


def build_graph() -> StateGraph:
    """
    Construct and compile the LangGraph StateGraph for the
    ABC Technologies Customer Support Automation System.
    """
    graph = StateGraph(CustomerSupportState)

    # ── Add nodes ──────────────────────────────────────────────────
    graph.add_node("classify_intent",            classify_intent)
    graph.add_node("retrieve_context",           retrieve_context)
    graph.add_node("sales_agent",                sales_agent)
    graph.add_node("technical_agent",            technical_agent)
    graph.add_node("billing_agent",              billing_agent)
    graph.add_node("account_agent",              account_agent)
    graph.add_node("memory_agent",               memory_agent)
    graph.add_node("check_approval_required",    check_approval_required)
    graph.add_node("human_approval_node",        human_approval_node)
    graph.add_node("supervisor_node",            supervisor_node)
    graph.add_node("generate_final_response",    generate_final_response)

    # ── Entry point ────────────────────────────────────────────────
    graph.set_entry_point("classify_intent")

    # ── Linear edges ───────────────────────────────────────────────
    graph.add_edge("classify_intent", "retrieve_context")

    # ── Conditional edge: intent → agent ───────────────────────────
    graph.add_conditional_edges(
        "retrieve_context",
        route_query,
        {
            "sales_agent":     "sales_agent",
            "technical_agent": "technical_agent",
            "billing_agent":   "billing_agent",
            "account_agent":   "account_agent",
            "memory_agent":    "memory_agent",
        },
    )

    # ── All agents converge into approval check ────────────────────
    for agent in ("sales_agent", "technical_agent", "billing_agent", "account_agent", "memory_agent"):
        graph.add_edge(agent, "check_approval_required")

    # ── Conditional edge: approval required? ───────────────────────
    graph.add_conditional_edges(
        "check_approval_required",
        route_approval,
        {
            "human_approval_node": "human_approval_node",
            "supervisor_node":     "supervisor_node",
        },
    )

    # ── Human approval → supervisor ────────────────────────────────
    graph.add_edge("human_approval_node", "supervisor_node")

    # ── Supervisor → final response ────────────────────────────────
    graph.add_edge("supervisor_node", "generate_final_response")

    # ── Final response → END ───────────────────────────────────────
    graph.add_edge("generate_final_response", END)

    return graph.compile()

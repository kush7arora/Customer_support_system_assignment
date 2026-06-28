"""
Task 2: State Structure for the Customer Support Automation System.

This module defines the TypedDict-based state that flows through the LangGraph
workflow, carrying all information needed at each node.
"""

from typing import TypedDict, Optional, List, Literal


class CustomerSupportState(TypedDict):
    """
    Central state object passed between all LangGraph nodes.

    Fields
    ------
    customer_id : str
        Unique identifier for the customer (used for memory lookup).
    customer_name : str
        Customer's name extracted from conversation.
    query : str
        The original customer query.
    intent : str
        Classified intent: "Sales", "Technical", "Billing", "Account", "Memory".
    department : str
        Routed department matching the intent.
    retrieved_context : str
        Relevant text retrieved from the RAG knowledge base.
    conversation_history : List[dict]
        Prior messages for this customer from SQLite memory.
    requires_approval : bool
        True when the request type mandates human-in-the-loop review.
    approval_reason : str
        Why this request requires human approval.
    human_approved : Optional[bool]
        None = pending, True = approved, False = rejected.
    agent_response : str
        Response drafted by the specialised support agent.
    supervisor_feedback : str
        Feedback or edits provided by the Supervisor agent.
    final_response : str
        The polished response ultimately delivered to the customer.
    messages : List[dict]
        Running log of all node actions for traceability.
    """

    customer_id: str
    customer_name: str
    query: str
    intent: str
    department: str
    retrieved_context: str
    conversation_history: List[dict]
    requires_approval: bool
    approval_reason: str
    human_approved: Optional[bool]
    agent_response: str
    supervisor_feedback: str
    final_response: str
    messages: List[dict]


def initial_state(customer_id: str, query: str, customer_name: str = "Customer") -> CustomerSupportState:
    """Return a blank CustomerSupportState pre-populated with the incoming query."""
    return CustomerSupportState(
        customer_id=customer_id,
        customer_name=customer_name,
        query=query,
        intent="",
        department="",
        retrieved_context="",
        conversation_history=[],
        requires_approval=False,
        approval_reason="",
        human_approved=None,
        agent_response="",
        supervisor_feedback="",
        final_response="",
        messages=[],
    )

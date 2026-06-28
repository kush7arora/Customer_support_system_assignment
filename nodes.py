"""
Tasks 3-5, 8-9: LangGraph nodes for the Customer Support Automation System.

Nodes implemented
-----------------
  classify_intent       - Task 3: Intent classification
  route_query           - Task 4: Conditional routing (edge function)
  sales_agent           - Task 5: Sales support agent
  technical_agent       - Task 5: Technical support agent
  billing_agent         - Task 5: Billing support agent
  account_agent         - Task 5: Account support agent
  memory_agent          - Handles memory-recall queries
  retrieve_context      - Task 6: RAG retrieval node
  check_approval        - Task 8: Flags requests that need human review
  human_approval_node   - Task 8: Human-in-the-loop interaction
  supervisor_node       - Task 9: Supervisor validation / polish
  generate_final        - Assembles and stores the final response
"""


from state import CustomerSupportState
from rag_pipeline import RAGPipeline
from memory_manager import MemoryManager

from langchain_ollama import ChatOllama

# ------------------------------------------------------------------
# Shared singletons (initialised once)
# ------------------------------------------------------------------

_rag: RAGPipeline   = None
_mem: MemoryManager = None
_llm: ChatOllama = None


def _get_rag() -> RAGPipeline:
    global _rag
    if _rag is None:
        _rag = RAGPipeline()
    return _rag


def _get_mem() -> MemoryManager:
    global _mem
    if _mem is None:
        _mem = MemoryManager()
    return _mem


def _get_llm() -> ChatOllama:
    global _llm
    if _llm is None:
        _llm = ChatOllama(
            model="qwen3:4b",   # or "llama3", "mistral", etc.
            temperature=0.3,
        )
    return _llm


def _llm_call(system_prompt: str, user_prompt: str) -> str:
    """Convenience wrapper: call the LLM and return the text response."""
    from langchain_core.messages import SystemMessage, HumanMessage
    llm = _get_llm()
    messages = [SystemMessage(content=system_prompt), HumanMessage(content=user_prompt)]
    response = llm.invoke(messages)
    return response.content.strip()


# ------------------------------------------------------------------
# HIGH-RISK REQUEST KEYWORDS (Task 8)
# ------------------------------------------------------------------

HIGH_RISK_KEYWORDS = {
    "refund":                  "Refund request requires supervisor approval.",
    "cancel subscription":     "Subscription cancellation requires supervisor approval.",
    "cancel my subscription":  "Subscription cancellation requires supervisor approval.",
    "account closure":         "Account closure requires supervisor approval.",
    "close my account":        "Account closure requires supervisor approval.",
    "delete my account":       "Account closure requires supervisor approval.",
    "compensation":            "Compensation request requires supervisor approval.",
    "escalate":                "Escalation to management requires supervisor approval.",
    "speak to manager":        "Escalation to management requires supervisor approval.",
    "talk to manager":         "Escalation to management requires supervisor approval.",
}


# ==================================================================
# Task 3 — Intent Classification Node
# ==================================================================

def classify_intent(state: CustomerSupportState) -> CustomerSupportState:
    """
    Classify the customer query into one of five intents:
      Sales | Technical | Billing | Account | Memory
    """
    query = state["query"].lower()

    # Memory recall shortcut (no LLM call needed)
    memory_keywords = [
        "previous issue", "last issue", "previous query", "earlier problem",
        "what did i ask", "my previous", "last time", "previous support",
        "my history",
    ]
    if any(kw in query for kw in memory_keywords):
        state["intent"] = "Memory"
        state["messages"].append({"node": "classify_intent", "result": "Memory (rule-based)"})
        return state

    system_prompt = """You are an intent classifier for ABC Technologies customer support.
Classify the customer's query into EXACTLY ONE of these categories:
- Sales       : product information, pricing, subscription plans, free trials, discounts
- Technical   : application errors, crashes, installation, login problems, configuration
- Billing     : invoices, payments, refunds, subscription cancellation, charges
- Account     : password reset, profile updates, account activation/deactivation, account closure
- Memory      : asking about previous interactions, conversation history, past issues

Reply with ONLY the single category name. No punctuation, no explanation."""

    intent = _llm_call(system_prompt, f"Customer query: {state['query']}")
    # Sanitise: ensure intent is one of the five valid values
    valid = {"Sales", "Technical", "Billing", "Account", "Memory"}
    intent = intent.strip().capitalize()
    if intent not in valid:
        intent = "Sales"   # fallback

    state["intent"] = intent
    state["messages"].append({"node": "classify_intent", "result": intent})
    print(f"[Intent Classifier] → {intent}")
    return state


# ==================================================================
# Task 4 — Conditional Routing Edge
# ==================================================================

def route_query(state: CustomerSupportState) -> str:
    """
    Return the name of the next node based on classified intent.
    This function is used as the conditional edge in the LangGraph graph.
    """
    routing_map = {
        "Sales":     "sales_agent",
        "Technical": "technical_agent",
        "Billing":   "billing_agent",
        "Account":   "account_agent",
        "Memory":    "memory_agent",
    }
    destination = routing_map.get(state["intent"], "sales_agent")
    print(f"[Router] Intent='{state['intent']}' → Node='{destination}'")
    return destination


# ==================================================================
# Task 6 — RAG Retrieval Node
# ==================================================================

def retrieve_context(state: CustomerSupportState) -> CustomerSupportState:
    """Retrieve relevant knowledge-base passages for the query."""
    rag = _get_rag()
    context = rag.retrieve(state["query"])
    state["retrieved_context"] = context
    state["messages"].append({"node": "retrieve_context", "chars_retrieved": len(context)})
    print(f"[RAG] Retrieved {len(context)} chars of context.")
    return state


# ==================================================================
# Task 5 — Specialised Support Agents
# ==================================================================

def _base_agent_prompt(department: str, specialisation: str) -> str:
    return f"""You are an expert {department} Support Agent for ABC Technologies.
Your specialisation: {specialisation}

Guidelines:
- Be professional, empathetic, and concise.
- Use the retrieved knowledge base context when answering.
- If the issue requires human approval (e.g. refunds), acknowledge it and inform the customer.
- Always end with an offer to help further.
"""


def sales_agent(state: CustomerSupportState) -> CustomerSupportState:
    """Task 5: Sales Support Agent — handles pricing, plans, product info."""
    state["department"] = "Sales"
    mem = _get_mem()
    history = mem.format_history(state["customer_id"])

    prompt = f"""Customer: {state['customer_name']}
Query: {state['query']}

Knowledge Base Context:
{state['retrieved_context']}

Conversation History:
{history}

Provide a helpful Sales response."""

    response = _llm_call(
        _base_agent_prompt("Sales", "subscription plans, pricing, product features, free trials, discounts"),
        prompt,
    )
    state["agent_response"] = response
    state["messages"].append({"node": "sales_agent", "response_len": len(response)})
    print("[Sales Agent] Response generated.")
    return state


def technical_agent(state: CustomerSupportState) -> CustomerSupportState:
    """Task 5: Technical Support Agent — handles errors, crashes, configuration."""
    state["department"] = "Technical"
    mem = _get_mem()
    history = mem.format_history(state["customer_id"])

    prompt = f"""Customer: {state['customer_name']}
Query: {state['query']}

Knowledge Base Context:
{state['retrieved_context']}

Conversation History:
{history}

Provide a step-by-step technical resolution."""

    response = _llm_call(
        _base_agent_prompt("Technical", "application errors, crashes, installation, login issues, configuration"),
        prompt,
    )
    state["agent_response"] = response
    state["messages"].append({"node": "technical_agent", "response_len": len(response)})
    print("[Technical Agent] Response generated.")
    return state


def billing_agent(state: CustomerSupportState) -> CustomerSupportState:
    """Task 5: Billing Support Agent — handles invoices, payments, refunds."""
    state["department"] = "Billing"
    mem = _get_mem()
    history = mem.format_history(state["customer_id"])

    prompt = f"""Customer: {state['customer_name']}
Query: {state['query']}

Knowledge Base Context:
{state['retrieved_context']}

Conversation History:
{history}

Provide a helpful Billing response. If a refund or subscription cancellation is involved, 
mention that it requires supervisor approval and that the team will follow up within 2 business days."""

    response = _llm_call(
        _base_agent_prompt("Billing", "invoices, payment issues, refunds, subscription changes"),
        prompt,
    )
    state["agent_response"] = response
    state["messages"].append({"node": "billing_agent", "response_len": len(response)})
    print("[Billing Agent] Response generated.")
    return state


def account_agent(state: CustomerSupportState) -> CustomerSupportState:
    """Task 5: Account Support Agent — handles passwords, profiles, activation."""
    state["department"] = "Account"
    mem = _get_mem()
    history = mem.format_history(state["customer_id"])

    prompt = f"""Customer: {state['customer_name']}
Query: {state['query']}

Knowledge Base Context:
{state['retrieved_context']}

Conversation History:
{history}

Provide clear account management instructions."""

    response = _llm_call(
        _base_agent_prompt("Account", "password reset, profile updates, account activation/deactivation"),
        prompt,
    )
    state["agent_response"] = response
    state["messages"].append({"node": "account_agent", "response_len": len(response)})
    print("[Account Agent] Response generated.")
    return state


def memory_agent(state: CustomerSupportState) -> CustomerSupportState:
    """Handles memory-recall queries without routing to a department."""
    state["department"] = "Memory Recall"
    mem = _get_mem()
    history = mem.format_history(state["customer_id"])
    last    = mem.get_last_issue(state["customer_id"])

    if last:
        prompt = f"""Customer {state['customer_name']} is asking about their previous support interactions.

Their query: {state['query']}

Here is their conversation history:
{history}

Their most recent issue was:
  Department: {last.get('department', 'N/A')}
  Query: {last.get('query', 'N/A')}
  Date: {last.get('timestamp', 'N/A')}

Provide a personalised, helpful summary of their previous interactions."""
    else:
        prompt = f"""Customer {state['customer_name']} is asking about their previous support interactions.
Their query: {state['query']}
There is NO previous conversation history for this customer.
Politely inform them and offer to help with a new issue."""

    response = _llm_call(
        "You are a helpful customer support agent for ABC Technologies with access to conversation history.",
        prompt,
    )
    state["agent_response"] = response
    state["messages"].append({"node": "memory_agent", "had_history": last is not None})
    print(f"[Memory Agent] History found: {last is not None}")
    return state


# ==================================================================
# Task 8 — Human-in-the-Loop Nodes
# ==================================================================

def check_approval_required(state: CustomerSupportState) -> CustomerSupportState:
    """
    Inspect the query and agent response for high-risk keywords.
    Sets requires_approval=True when human sign-off is mandatory.
    """
    combined = (state["query"] + " " + state["agent_response"]).lower()

    for keyword, reason in HIGH_RISK_KEYWORDS.items():
        if keyword in combined:
            state["requires_approval"] = True
            state["approval_reason"]   = reason
            state["human_approved"]    = None   # pending
            print(f"[Approval Check] 🔴 Approval REQUIRED — {reason}")
            state["messages"].append({"node": "check_approval", "requires_approval": True, "reason": reason})
            return state

    state["requires_approval"] = False
    state["human_approved"]    = True   # auto-approved
    print("[Approval Check] ✅ No approval required — auto-approved.")
    state["messages"].append({"node": "check_approval", "requires_approval": False})
    return state


def route_approval(state: CustomerSupportState) -> str:
    """Edge function: go to human approval node if needed, else skip to supervisor."""
    if state["requires_approval"]:
        return "human_approval_node"
    return "supervisor_node"


def human_approval_node(state: CustomerSupportState) -> CustomerSupportState:
    """
    Task 8: Human-in-the-Loop approval.
    In production this would pause and wait for a supervisor UI action.
    For the demo we simulate interactive approval via console input.
    """
    print("\n" + "="*60)
    print("⚠️  HUMAN SUPERVISOR APPROVAL REQUIRED")
    print("="*60)
    print(f"Customer   : {state['customer_name']} (ID: {state['customer_id']})")
    print(f"Query      : {state['query']}")
    print(f"Reason     : {state['approval_reason']}")
    print(f"Department : {state['department']}")
    print("\nDraft Response:")
    print("-"*40)
    print(state["agent_response"])
    print("-"*40)

    # Interactive prompt for demo; defaults to 'y' in non-interactive environments
    try:
        decision = input("\nApprove this response? [y/n]: ").strip().lower()
    except EOFError:
        decision = "y"   # non-interactive (CI / automated run) → auto-approve

    if decision == "y":
        state["human_approved"] = True
        print("✅ Supervisor APPROVED the response.")
        state["messages"].append({"node": "human_approval", "decision": "approved"})
    else:
        state["human_approved"] = False
        print("❌ Supervisor REJECTED the response.")
        state["agent_response"] = (
            "Thank you for contacting ABC Technologies. Your request has been reviewed "
            "by our team. Unfortunately, we are unable to process your request at this "
            "time. A support specialist will contact you within 2 business days with "
            "further information. We apologise for any inconvenience."
        )
        state["messages"].append({"node": "human_approval", "decision": "rejected"})

    print("="*60 + "\n")
    return state


# ==================================================================
# Task 9 — Supervisor Agent
# ==================================================================

def supervisor_node(state: CustomerSupportState) -> CustomerSupportState:
    """
    Task 9: Supervisor Agent validates and improves the draft response.
    Checks tone, accuracy, completeness, and policy compliance.
    """
    approval_note = ""
    if state["requires_approval"]:
        status = "APPROVED" if state["human_approved"] else "REJECTED"
        approval_note = f"\nNote: This response went through human approval. Status: {status}"

    system = """You are a senior customer support supervisor at ABC Technologies.
Your job is to review and improve the draft response from a support agent.

Check for:
1. Professional and empathetic tone
2. Accuracy based on knowledge base context
3. Completeness — does it fully address the customer's query?
4. Policy compliance
5. Grammar and clarity

Return the IMPROVED final response only. Do not include meta-commentary."""

    user_prompt = f"""Customer Query: {state['query']}
Department: {state['department']}{approval_note}

Knowledge Base Context:
{state['retrieved_context']}

Draft Agent Response:
{state['agent_response']}

Please review and return the improved final response."""

    improved = _llm_call(system, user_prompt)
    state["supervisor_feedback"] = "Response reviewed and improved by Supervisor."
    state["agent_response"]      = improved      # replace with improved version
    state["messages"].append({"node": "supervisor", "improved": True})
    print("[Supervisor] Response reviewed and improved.")
    return state


# ==================================================================
# Final Response Generation
# ==================================================================

def generate_final_response(state: CustomerSupportState) -> CustomerSupportState:
    """
    Assemble the final response and persist the interaction to SQLite memory.
    """
    final = state["agent_response"]
    state["final_response"] = final

    # Persist to SQLite memory (Task 7)
    mem = _get_mem()
    mem.store_interaction(
        customer_id=state["customer_id"],
        customer_name=state["customer_name"],
        query=state["query"],
        response=final,
        intent=state["intent"],
        department=state["department"],
        metadata={"approval_required": state["requires_approval"], "approved": state["human_approved"]},
    )

    state["messages"].append({"node": "generate_final", "stored_to_memory": True})
    print("[Final] Response finalised and stored in memory.")
    return state

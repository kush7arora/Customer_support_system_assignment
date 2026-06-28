"""
Task 10: Demonstration of the ABC Technologies Customer Support Automation System.

Five sample queries are processed in sequence to showcase:
  Query 1 → Sales routing
  Query 2 → Account routing
  Query 3 → Technical routing
  Query 4 → Billing + Human-in-the-Loop approval
  Query 5 → Memory recall
"""

import os
import sys
from dotenv import load_dotenv

load_dotenv()



from workflow import build_graph
from state import initial_state

# ------------------------------------------------------------------
# Sample Queries (Task 10)
# ------------------------------------------------------------------

DEMO_QUERIES = [
    {
        "id": 1,
        "customer_id": "CUST001",
        "customer_name": "Alice Johnson",
        "query": "What are the pricing plans available for your software?",
        "expected_path": "Sales",
    },
    {
        "id": 2,
        "customer_id": "CUST001",
        "customer_name": "Alice Johnson",
        "query": "I forgot my account password.",
        "expected_path": "Account",
    },
    {
        "id": 3,
        "customer_id": "CUST002",
        "customer_name": "Bob Smith",
        "query": "My application crashes whenever I upload a file.",
        "expected_path": "Technical",
    },
    {
        "id": 4,
        "customer_id": "CUST003",
        "customer_name": "Carol Davis",
        "query": "I need a refund for my annual subscription.",
        "expected_path": "Billing + Human Approval",
    },
    {
        "id": 5,
        "customer_id": "CUST001",
        "customer_name": "Alice Johnson",
        "query": "What was my previous support issue?",
        "expected_path": "Memory Recall",
    },
]


# ------------------------------------------------------------------
# Runner
# ------------------------------------------------------------------

def run_demo():
    print("\n" + "="*70)
    print("   ABC Technologies — AI Customer Support Automation System")
    print("   Powered by LangGraph + RAG + SQLite Memory + Human-in-the-Loop")
    print("="*70)

    # Build the compiled graph (once)
    print("\n[System] Initialising LangGraph workflow and RAG pipeline …")
    graph = build_graph()
    print("[System] Ready.\n")

    results = []

    for demo in DEMO_QUERIES:
        print("\n" + "─"*70)
        print(f"QUERY {demo['id']} of {len(DEMO_QUERIES)}")
        print(f"Customer      : {demo['customer_name']} (ID: {demo['customer_id']})")
        print(f"Query         : {demo['query']}")
        print(f"Expected Path : {demo['expected_path']}")
        print("─"*70)

        # Build initial state
        state = initial_state(
            customer_id=demo["customer_id"],
            query=demo["query"],
            customer_name=demo["customer_name"],
        )

        # Run the graph
        final_state = graph.invoke(state)

        # Print outcome
        print(f"\n📋 RESULT")
        print(f"  Intent     : {final_state['intent']}")
        print(f"  Department : {final_state['department']}")
        print(f"  Approval   : {'Required — ' + ('APPROVED ✅' if final_state['human_approved'] else 'REJECTED ❌') if final_state['requires_approval'] else 'Not required ✅'}")
        print(f"\n💬 FINAL RESPONSE TO CUSTOMER:")
        print("─"*40)
        print(final_state["final_response"])
        print("─"*40)

        results.append({
            "query_id":    demo["id"],
            "query":       demo["query"],
            "intent":      final_state["intent"],
            "department":  final_state["department"],
            "approved":    final_state["human_approved"],
            "response":    final_state["final_response"],
        })

        input("\n[Press ENTER to continue to next query…]\n") if demo["id"] < len(DEMO_QUERIES) else None

    # Summary table
    print("\n" + "="*70)
    print("DEMONSTRATION SUMMARY")
    print("="*70)
    print(f"{'#':<4} {'Intent':<12} {'Department':<18} {'Approval':<15} {'Query (truncated)'}")
    print("─"*70)
    for r in results:
        approval = "Required" if r["approved"] is not None and r["approved"] is not True or r["approved"] is None else "Not required"
        if r["approved"] is True and r["approved"] is not None:
            # check if it was required
            pass
        q_short = r["query"][:35] + "…" if len(r["query"]) > 35 else r["query"]
        print(f"{r['query_id']:<4} {r['intent']:<12} {r['department']:<18} {str(r['approved']):<15} {q_short}")
    print("="*70)
    print("\n[Demo complete] All interactions saved to memory.db")


if __name__ == "__main__":
    run_demo()

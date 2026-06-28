# ABC Technologies — AI Customer Support Automation System

A fully functional **LangGraph**-based customer support automation system featuring:
- Intent classification & conditional routing
- Specialised support agents (Sales, Technical, Billing, Account)
- RAG pipeline (ChromaDB + sentence-transformers)
- SQLite conversation memory
- Human-in-the-Loop approval workflow
- Supervisor agent for response quality control

---

## Project Structure

```
customer_support_system/
├── main.py               # Task 10: Demo entry point
├── workflow.py           # Task 1: LangGraph graph definition
├── state.py              # Task 2: State TypedDict
├── nodes.py              # Tasks 3-5, 8-9: All graph nodes
├── rag_pipeline.py       # Task 6: RAG with ChromaDB
├── memory_manager.py     # Task 7: SQLite memory
├── knowledge_base.py     # Source documents for RAG
├── memory.db             # SQLite database (auto-created on first run)
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

---

## Setup Instructions

### 1. Prerequisites
- Python 3.10+
- An OpenAI API key (GPT-4o-mini is used)

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Environment Variable

Create a `.env` file in the project root:

```
OPENAI_API_KEY=sk-your-key-here
```

Or export directly:

```bash
export OPENAI_API_KEY=sk-your-key-here
```

### 4. Run the Demo

```bash
python main.py
```

The system will process all 5 demonstration queries interactively.

---

## Architecture Overview

```
Customer Query
     │
     ▼
[classify_intent]          — GPT-4o-mini classifies intent
     │
     ▼
[retrieve_context]         — ChromaDB RAG retrieves relevant KB passages
     │
     ▼ (conditional)
[sales / technical /       — Specialised agent generates draft response
 billing / account /
 memory agent]
     │
     ▼
[check_approval_required]  — Checks for refund/cancellation/closure keywords
     │
     ├── YES ──► [human_approval_node]  — Console prompt for supervisor
     │
     └── NO ──► (skip)
     │
     ▼
[supervisor_node]          — GPT-4o-mini reviews & improves response
     │
     ▼
[generate_final_response]  — Stores to SQLite, returns final response
     │
     ▼
Customer receives response
```

---

## Human-in-the-Loop

The following request types **require supervisor approval** before the response is sent:

| Request Type                | Trigger keyword             |
|-----------------------------|-----------------------------|
| Refund request              | "refund"                    |
| Subscription cancellation   | "cancel subscription"       |
| Account closure             | "close my account"          |
| Compensation request        | "compensation"              |
| Escalation to management    | "speak to manager"          |

When triggered, the system pauses and prompts:
```
Approve this response? [y/n]:
```
- `y` → response is approved and sent to the supervisor for polishing
- `n` → a rejection message is sent to the customer instead

---

## SQLite Memory Schema

```sql
CREATE TABLE conversations (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id   TEXT    NOT NULL,
    customer_name TEXT    NOT NULL DEFAULT 'Customer',
    timestamp     TEXT    NOT NULL,
    query         TEXT    NOT NULL,
    intent        TEXT,
    department    TEXT,
    response      TEXT,
    metadata      TEXT    -- JSON blob
);
CREATE INDEX idx_customer_id ON conversations (customer_id);
```

---

## Knowledge Base Documents

The RAG pipeline ingests four documents:

| Document                   | Contents                                          |
|----------------------------|---------------------------------------------------|
| Company Policy Document    | Refund, cancellation, closure, escalation policy  |
| Pricing Guide              | Plans, add-ons, discounts, payment methods        |
| Technical Manual           | System requirements, error solutions, API config  |
| FAQ Document               | Common questions and self-service answers         |

---

## Sample Queries & Expected Paths

| # | Query                                        | Path                        |
|---|----------------------------------------------|-----------------------------|
| 1 | What are the pricing plans?                  | Sales                       |
| 2 | I forgot my account password.                | Account                     |
| 3 | My app crashes when I upload a file.         | Technical                   |
| 4 | I need a refund for my annual subscription.  | Billing + Human Approval    |
| 5 | What was my previous support issue?          | Memory Recall               |

---

## Dependencies

See `requirements.txt`. Key packages:

- `langgraph` — graph orchestration
- `langchain`, `langchain-openai` — LLM integration
- `chromadb` — vector store for RAG
- `sentence-transformers` — local embeddings (all-MiniLM-L6-v2)
- `openai` — GPT-4o-mini API
- `python-dotenv` — environment variable management

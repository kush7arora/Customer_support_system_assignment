"""
Task 7: SQLite-based Memory for storing and retrieving customer conversation history.

The MemoryManager class provides:
  - store_interaction()  : save a customer query + response pair
  - get_history()        : retrieve all past interactions for a customer
  - get_last_issue()     : retrieve the most recent support issue for a customer
  - format_history()     : format history as readable text for injection into prompts
"""

import sqlite3
import json
import os
from datetime import datetime
from typing import List, Dict, Optional


DB_PATH = os.path.join(os.path.dirname(__file__), "memory.db")


class MemoryManager:
    """Manages persistent customer conversation history using SQLite."""

    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self._init_db()

    # ------------------------------------------------------------------
    # Database Initialisation
    # ------------------------------------------------------------------

    def _init_db(self):
        """Create the conversations table if it does not exist."""
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS conversations (
                    id          INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id TEXT    NOT NULL,
                    customer_name TEXT  NOT NULL DEFAULT 'Customer',
                    timestamp   TEXT    NOT NULL,
                    query       TEXT    NOT NULL,
                    intent      TEXT,
                    department  TEXT,
                    response    TEXT,
                    metadata    TEXT
                )
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_customer_id
                ON conversations (customer_id)
            """)
            conn.commit()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def store_interaction(
        self,
        customer_id: str,
        customer_name: str,
        query: str,
        response: str,
        intent: str = "",
        department: str = "",
        metadata: Optional[Dict] = None,
    ) -> None:
        """Persist a single query/response interaction for a customer."""
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO conversations
                    (customer_id, customer_name, timestamp, query, intent, department, response, metadata)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    customer_id,
                    customer_name,
                    datetime.utcnow().isoformat(),
                    query,
                    intent,
                    department,
                    response,
                    json.dumps(metadata or {}),
                ),
            )
            conn.commit()

    def get_history(self, customer_id: str, limit: int = 10) -> List[Dict]:
        """Return the last `limit` interactions for a customer, oldest first."""
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT timestamp, query, intent, department, response
                FROM conversations
                WHERE customer_id = ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (customer_id, limit),
            ).fetchall()

        interactions = []
        for row in reversed(rows):          # reverse so oldest is first
            interactions.append({
                "timestamp":  row[0],
                "query":      row[1],
                "intent":     row[2],
                "department": row[3],
                "response":   row[4],
            })
        return interactions

    def get_last_issue(self, customer_id: str) -> Optional[Dict]:
        """Return the most recent interaction for a customer."""
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT timestamp, query, intent, department, response
                FROM conversations
                WHERE customer_id = ?
                ORDER BY id DESC
                LIMIT 1
                """,
                (customer_id,),
            ).fetchone()

        if row:
            return {
                "timestamp":  row[0],
                "query":      row[1],
                "intent":     row[2],
                "department": row[3],
                "response":   row[4],
            }
        return None

    def format_history(self, customer_id: str, limit: int = 5) -> str:
        """Return conversation history as a human-readable string."""
        history = self.get_history(customer_id, limit=limit)
        if not history:
            return "No previous conversation history found for this customer."

        lines = ["Previous conversation history:"]
        for i, item in enumerate(history, 1):
            lines.append(
                f"\n[Interaction {i} | {item['timestamp']} | {item['department'] or 'General'}]"
            )
            lines.append(f"  Customer: {item['query']}")
            lines.append(f"  Support:  {item['response'][:200]}{'...' if len(item['response']) > 200 else ''}")
        return "\n".join(lines)

    def get_schema(self) -> str:
        """Return the SQL schema (useful for documentation/submission)."""
        return """
-- ABC Technologies Customer Support Memory Schema
CREATE TABLE IF NOT EXISTS conversations (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id   TEXT    NOT NULL,
    customer_name TEXT    NOT NULL DEFAULT 'Customer',
    timestamp     TEXT    NOT NULL,            -- ISO-8601 UTC timestamp
    query         TEXT    NOT NULL,            -- Raw customer query
    intent        TEXT,                        -- Classified intent
    department    TEXT,                        -- Routed department
    response      TEXT,                        -- Final response sent to customer
    metadata      TEXT                         -- JSON blob for extra fields
);
CREATE INDEX IF NOT EXISTS idx_customer_id ON conversations (customer_id);
        """

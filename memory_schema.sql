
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
        

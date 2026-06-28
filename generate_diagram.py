"""Generate the LangGraph workflow architecture diagram."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.patheffects as pe

fig, ax = plt.subplots(1, 1, figsize=(18, 14))
ax.set_xlim(0, 18)
ax.set_ylim(0, 14)
ax.axis("off")
fig.patch.set_facecolor("#0f1117")
ax.set_facecolor("#0f1117")

# ── Colour palette ──────────────────────────────────────────────────
C_BG       = "#0f1117"
C_START    = "#22c55e"   # green
C_CLASSIFY = "#6366f1"   # indigo
C_RAG      = "#0ea5e9"   # sky blue
C_AGENT    = "#f59e0b"   # amber
C_APPROVAL = "#ef4444"   # red
C_HUMAN    = "#f97316"   # orange
C_SUPER    = "#8b5cf6"   # purple
C_FINAL    = "#10b981"   # emerald
C_END      = "#22c55e"   # green
C_MEMORY   = "#14b8a6"   # teal
C_TEXT     = "#f8fafc"
C_MUTED    = "#94a3b8"
C_COND     = "#fbbf24"   # conditional edge colour
C_EDGE     = "#475569"   # regular edge colour

def draw_box(ax, x, y, w, h, label, sublabel="", color="#334155", text_color=C_TEXT, fontsize=9):
    box = FancyBboxPatch((x - w/2, y - h/2), w, h,
                         boxstyle="round,pad=0.08", linewidth=1.5,
                         edgecolor=color, facecolor=color + "33")
    ax.add_patch(box)
    if sublabel:
        ax.text(x, y + 0.12, label, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=text_color,
                fontfamily="monospace")
        ax.text(x, y - 0.22, sublabel, ha="center", va="center",
                fontsize=7, color=C_MUTED)
    else:
        ax.text(x, y, label, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=text_color,
                fontfamily="monospace")

def arrow(ax, x1, y1, x2, y2, color=C_EDGE, label="", lw=1.5):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color,
                                lw=lw, mutation_scale=14))
    if label:
        mx, my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx + 0.05, my + 0.08, label, fontsize=7, color=color,
                ha="center", style="italic")

# ── Title ────────────────────────────────────────────────────────────
ax.text(9, 13.5, "ABC Technologies — Customer Support Automation System",
        ha="center", va="center", fontsize=14, fontweight="bold",
        color=C_TEXT, fontfamily="monospace")
ax.text(9, 13.1, "LangGraph Workflow Architecture  |  Tasks 1-10",
        ha="center", va="center", fontsize=9, color=C_MUTED)

# ── Column x-positions ───────────────────────────────────────────────
#   START → classify → retrieve → [agents] → approval → human → supervisor → final → END

X_START    = 9.0
X_CLASSIFY = 9.0
X_RAG      = 9.0
X_AGENTS   = 9.0   # centred; agents spread horizontally
X_APPROVAL = 9.0
X_HUMAN    = 6.0
X_SUPER    = 9.0
X_FINAL    = 9.0
X_END      = 9.0

# ── Rows (y) ─────────────────────────────────────────────────────────
Y_START    = 12.5
Y_CLASSIFY = 11.4
Y_RAG      = 10.3
Y_AGENTS   =  8.7     # agent boxes row
Y_APPROVAL =  7.3
Y_HUMAN    =  6.2
Y_SUPER    =  5.1
Y_FINAL    =  4.0
Y_END      =  3.0

# ── START ─────────────────────────────────────────────────────────────
draw_box(ax, X_START, Y_START, 2.2, 0.55, "▶  START", color=C_START, fontsize=10)

# ── classify_intent ──────────────────────────────────────────────────
draw_box(ax, X_CLASSIFY, Y_CLASSIFY, 3.8, 0.7, "classify_intent",
         "Task 3 | GPT-4o-mini intent detection", color=C_CLASSIFY)

# ── retrieve_context ─────────────────────────────────────────────────
draw_box(ax, X_RAG, Y_RAG, 3.8, 0.7, "retrieve_context",
         "Task 6 | TF-IDF RAG over 4 KB documents", color=C_RAG)

# ── Agents (5 boxes spread horizontally) ────────────────────────────
agent_configs = [
    (2.5,  "sales_agent",     "Sales",     C_AGENT),
    (5.2,  "technical_agent", "Technical", C_AGENT),
    (7.9,  "billing_agent",   "Billing",   C_AGENT),
    (10.6, "account_agent",   "Account",   C_AGENT),
    (13.3, "memory_agent",    "Memory",    C_MEMORY),
]
for ax_x, node, dept, col in agent_configs:
    draw_box(ax, ax_x, Y_AGENTS, 2.4, 0.8, node,
             f"Task 5 | {dept}", color=col, fontsize=8)

# ── check_approval_required ──────────────────────────────────────────
draw_box(ax, X_APPROVAL, Y_APPROVAL, 4.2, 0.7, "check_approval_required",
         "Task 8 | keyword-based high-risk detection", color=C_APPROVAL)

# ── human_approval_node ──────────────────────────────────────────────
draw_box(ax, X_HUMAN, Y_HUMAN, 3.8, 0.7, "human_approval_node",
         "Task 8 | Supervisor console approve/reject", color=C_HUMAN)

# ── supervisor_node ──────────────────────────────────────────────────
draw_box(ax, X_SUPER, Y_SUPER, 3.8, 0.7, "supervisor_node",
         "Task 9 | GPT-4o-mini quality review", color=C_SUPER)

# ── generate_final_response ──────────────────────────────────────────
draw_box(ax, X_FINAL, Y_FINAL, 4.2, 0.7, "generate_final_response",
         "Task 7 | SQLite memory store + final output", color=C_FINAL)

# ── END ──────────────────────────────────────────────────────────────
draw_box(ax, X_END, Y_END, 2.2, 0.55, "⏹  END", color=C_END, fontsize=10)

# ── Arrows ───────────────────────────────────────────────────────────
# START → classify
arrow(ax, X_START, Y_START - 0.28, X_CLASSIFY, Y_CLASSIFY + 0.35, color=C_START, lw=2)

# classify → retrieve
arrow(ax, X_CLASSIFY, Y_CLASSIFY - 0.35, X_RAG, Y_RAG + 0.35, color=C_CLASSIFY, lw=2)

# retrieve → each agent (conditional edges)
ax.text(9.3, 9.65, "conditional route_query", fontsize=7, color=C_COND, style="italic", ha="center")
for ax_x, _, _, _ in agent_configs:
    arrow(ax, X_RAG, Y_RAG - 0.35, ax_x, Y_AGENTS + 0.4, color=C_COND, lw=1.2)

# each agent → check_approval
for ax_x, _, _, _ in agent_configs:
    arrow(ax, ax_x, Y_AGENTS - 0.4, X_APPROVAL, Y_APPROVAL + 0.35, color=C_EDGE, lw=1.2)

# check_approval → human_approval (conditional)
arrow(ax, X_APPROVAL - 2.0, Y_APPROVAL, X_HUMAN + 1.8, Y_HUMAN, color=C_APPROVAL, lw=1.5)
ax.text(7.1, 6.77, "requires_approval=True", fontsize=7, color=C_APPROVAL, style="italic")

# check_approval → supervisor (skip path)
arrow(ax, X_APPROVAL + 0.1, Y_APPROVAL - 0.35, X_SUPER + 0.1, Y_SUPER + 0.35, color=C_EDGE, lw=1.5)
ax.text(9.7, 6.2, "auto-approved", fontsize=7, color=C_MUTED, style="italic")

# human_approval → supervisor
arrow(ax, X_HUMAN + 1.9, Y_HUMAN, X_SUPER - 1.9, Y_SUPER, color=C_HUMAN, lw=1.5)

# supervisor → final
arrow(ax, X_SUPER, Y_SUPER - 0.35, X_FINAL, Y_FINAL + 0.35, color=C_SUPER, lw=2)

# final → END
arrow(ax, X_FINAL, Y_FINAL - 0.35, X_END, Y_END + 0.28, color=C_FINAL, lw=2)

# ── Legend ───────────────────────────────────────────────────────────
legend_items = [
    (C_CLASSIFY, "Intent Classifier (Task 3)"),
    (C_RAG,      "RAG Retrieval (Task 6)"),
    (C_AGENT,    "Support Agents (Task 5)"),
    (C_MEMORY,   "Memory Agent (Task 7)"),
    (C_APPROVAL, "Approval Check (Task 8)"),
    (C_HUMAN,    "Human-in-the-Loop (Task 8)"),
    (C_SUPER,    "Supervisor Agent (Task 9)"),
    (C_FINAL,    "Final Response + SQLite (Task 7)"),
    (C_COND,     "Conditional Edge (Task 4)"),
]
lx, ly = 14.5, 9.5
ax.text(lx, ly + 0.4, "Legend", fontsize=9, fontweight="bold", color=C_TEXT, ha="left")
for i, (col, lbl) in enumerate(legend_items):
    y_pos = ly - i * 0.45
    rect = FancyBboxPatch((lx - 0.05, y_pos - 0.14), 0.4, 0.28,
                          boxstyle="round,pad=0.04", facecolor=col + "55",
                          edgecolor=col, linewidth=1.2)
    ax.add_patch(rect)
    ax.text(lx + 0.55, y_pos, lbl, fontsize=7.5, color=C_MUTED, va="center")

# ── Task labels on left margin ───────────────────────────────────────
task_labels = [
    (Y_CLASSIFY, "Task 3"),
    (Y_RAG,      "Task 6"),
    (Y_AGENTS,   "Task 4 + 5"),
    (Y_APPROVAL, "Task 8"),
    (Y_HUMAN,    "Task 8"),
    (Y_SUPER,    "Task 9"),
    (Y_FINAL,    "Task 7 + 10"),
]
for y_pos, lbl in task_labels:
    ax.text(0.4, y_pos, lbl, fontsize=7.5, color=C_MUTED, va="center",
            ha="left", style="italic")

plt.tight_layout(pad=0)
out = "/home/claude/customer_support_system/workflow_diagram.png"
plt.savefig(out, dpi=150, bbox_inches="tight", facecolor=C_BG)
plt.close()
print(f"Saved: {out}")

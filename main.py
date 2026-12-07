"""Document-Processing Agent with Human Approval (Opvia pitch demo).
Reads incoming SOPs, emails or support tickets, extracts structured data,
drafts the response or record, and routes it for human approval — every step
logged to an audit trail. Retries, cost tracking per run, and no action is
taken without approval. LLM_SEAM: extraction is rule-based here.
"""
import json, datetime

COST_PER_RUN = 0.02  # mock LLM cost in USD

def extract(msg):
    text = msg["text"]
    out = {"id": msg["id"], "type": msg["type"], "draft": "", "needs_approval": True, "cost_usd": COST_PER_RUN}
    if msg["type"] == "sop":
        out["draft"] = "Draft: filed as an SOP reference (SOP-7)."
        out["extracted"] = {"intent": "reference", "order": None}
        return out
    if "refund" in text.lower():
        out["draft"] = "Draft reply: sorry about the damage — replacement arranged; delivery-fee refund needs Finance approval (SOP-7, refunds over $100)."
        out["extracted"] = {"intent": "refund_request", "order": "#8841"}
    elif "delivery date" in text.lower():
        out["draft"] = "Draft reply: order #8842 is scheduled for delivery on 12 Dec 2026."
        out["extracted"] = {"intent": "delivery_query", "order": "#8842"}
    else:
        out["draft"] = "Draft: filed as an SOP reference (SOP-7)."
        out["extracted"] = {"intent": "reference", "order": None}
    return out

def run_with_retries(fn, attempts=3):
    """Retry wrapper with failure logging; raises only after all attempts."""
    last = None
    for i in range(attempts):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001 — demo retry
            last = e
            print(f"  attempt {i+1} failed: {e}; retrying...")
    raise last

def main():
    inbox = json.load(open("data/inbox.json"))
    audit, total_cost = [], 0.0
    for msg in inbox:
        result = run_with_retries(lambda m=msg: extract(m))
        total_cost += result["cost_usd"]
        audit.append({"ts": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                      "id": result["id"], "intent": result["extracted"]["intent"],
                      "action": "QUEUED_FOR_HUMAN_APPROVAL", "cost_usd": result["cost_usd"]})
        print(f"{result['id']} [{result['extracted']['intent']}] -> {result['draft']}")
        print("  Status: queued for human approval — nothing sent.")
    with open("audit_log.jsonl", "w") as f:
        for row in audit:
            f.write(json.dumps(row) + "\n")
    print(f"Audit trail written to audit_log.jsonl ({len(audit)} entries). Total mock cost: ${total_cost:.2f}")

if __name__ == "__main__":
    main()

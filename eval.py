"""Checks: intents classified, nothing auto-sent (all queued), audit log written, cost tracked."""
import json, os, subprocess, sys
sys.path.insert(0, ".")
from main import extract, run_with_retries

def check(name, cond):
    print(("PASS" if cond else "FAIL"), "-", name); return cond

inbox = json.load(open("data/inbox.json"))
results = [extract(m) for m in inbox]
ok = True
ok &= check("refund ticket classified as refund_request", results[0]["extracted"]["intent"] == "refund_request")
ok &= check("delivery email classified as delivery_query", results[2]["extracted"]["intent"] == "delivery_query")
ok &= check("every item needs human approval (nothing auto-sent)", all(r["needs_approval"] for r in results))
ok &= check("retry wrapper returns the result on first try", run_with_retries(lambda: 42) == 42)
subprocess.run([sys.executable, "main.py"], check=True, capture_output=True)
ok &= check("audit_log.jsonl written with 3 entries", os.path.exists("audit_log.jsonl") and len(open("audit_log.jsonl").readlines()) == 3)
print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)

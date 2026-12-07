# Document-Processing Agent with Human Approval — Opvia

Built for Amit Sahu's application — IIT Madras, Computer Science, Bengaluru, India. Available full-time now, remote from India.

## The problem
Opvia's AI Automation Engineer role is for automations that survive real operations across Ops, Marketing, Finance and Support on disconnected systems (Salesforce, HubSpot, Shopify, spreadsheets, ecommerce). The role explicitly demands retries, failure handling, monitoring, access controls, API/model cost control and human approval flows — not demos. Note: the Opvia entity on the job board is most likely Opvia.in (agency), not Seal/Opvia Ltd — this project makes no Seal/Neil claims.

## What this does
See `main.py` — runnable with the Python standard library only, no API keys needed.
A deterministic mock stands in where a real LLM API would plug in (marked `LLM_SEAM` in the code); swap that function for an OpenAI/Gemini/Claude call and nothing else changes.

## Run it
```bash
python3 main.py        # demo on the sample data in data/
python3 eval.py        # runs the checks and prints a pass/fail report
```

## Push it to GitHub
```bash
cd opvia-doc-processing-agent
git init
git add .
git commit -m "Initial commit: Document-Processing Agent with Human Approval — Opvia"
git branch -M main
git remote add origin https://github.com/zach-1o/opvia-doc-processing-agent.git
git push -u origin main
```
Repo name: `opvia-doc-processing-agent` — create it on github.com/zach-1o first (empty repo, no README).

# BountyTriage — consensus severity triage for bug bounty reports

Hunters burn submission credit on reports that turn out known-issue,
out-of-scope, or unreproducible. BountyTriage puts the first triage pass
on GenLayer: validators independently grade a report's validity and
severity and must agree on the verdict band (VALID / NEEDS_INFO /
INVALID) with severity within one level. Payout is deterministic from a
published table (LOW 2%, MEDIUM 10%, HIGH 35%, CRITICAL 100% of the
program max bounty) — subjective judgment never touches arithmetic.
Out-of-scope / known-issue / no-reproduction reports grade INVALID with
zero payout.

## Verified live (Studio testnet, 2026-12-15)
See `demo_result.json`: a first-depositor vault inflation report with a
passing PoC triaged VALID, and a known-issue oracle report with no
reproduction triaged INVALID / NONE / payout 0.

## Run
```bash
python3 -m venv venv && venv/bin/pip install genlayer-py
venv/bin/python deploy_demo.py
python3 tests/test_payout.py   # 6/6 PASS
```

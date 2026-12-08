#!/usr/bin/env python3
"""Markdown summary of the agent's budget use and recent batches, for the Actions run page. Shares only, no amounts."""
import json
from pathlib import Path

s = json.loads((Path(__file__).resolve().parent.parent / "agent" / "state.json").read_text())
print(f"### Daily research agent\n\n**{s.get('spent_share', 0):.1%}** of the budget used since {s.get('started', '?')}")
p = s.get("pending")
if p:
    print(f"\nPending batch `{p['id']}`, {len(p.get('jobs', {}))} requests, estimated {p.get('estimate_share', 0):.1%}")
print("\n| Collected | OK | Failed | Voices | New models | Share of budget |\n|---|---|---|---|---|---|")
for r in s.get("ledger", [])[-7:]:
    print(f"| {r['collected']} | {r['ok']} | {r['failed']} | {r['voices']} | {r['new_models']} | {r.get('share', 0):.1%} |")

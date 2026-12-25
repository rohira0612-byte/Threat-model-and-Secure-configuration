"""Rank risks.csv by likelihood x impact and write the two reports."""
import csv
from pathlib import Path

root = Path(__file__).parent
with open(root / "risks.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    r["score"] = int(r["likelihood"]) * int(r["impact"])
rows.sort(key=lambda r: (-r["score"], -int(r["impact"])))

def level(score):
    return "High" if score >= 12 else "Medium" if score >= 9 else "Low"

register = ["# Risk register", "", "Score = likelihood (1-5) x impact (1-5). High >= 12, Medium 9-11, Low < 9.", "",
            "| Rank | ID | STRIDE | Abuse case | L | I | Score | Level |", "|---|---|---|---|---|---|---|---|"]
checklist = ["# Prioritized hardening checklist", ""]
for n, r in enumerate(rows, 1):
    register.append(f"| {n} | {r['id']} | {r['stride']} | {r['abuse_case']} | {r['likelihood']} | {r['impact']} | {r['score']} | {level(r['score'])} |")
    checklist.append(f"- [ ] **{n}. {r['id']} ({level(r['score'])})**: {r['control']}. Verify: {r['verify']}.")

(root / "risk-register.md").write_text("\n".join(register) + "\n", encoding="utf-8")
(root / "hardening-checklist.md").write_text("\n".join(checklist) + "\n", encoding="utf-8")
print("\n".join(register))

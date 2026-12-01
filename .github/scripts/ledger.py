"""Rewrite the evidence ledger table in README.md from ledger.json.

Age and status are worked out from today's date (UTC), so the table ages on
its own: Current up to 30 days, Re-test due up to 90, Stale after that.
"""
import datetime, json, pathlib, re

root = pathlib.Path(__file__).resolve().parents[2]
entries = json.loads((root / "ledger.json").read_text(encoding="utf-8"))
today = datetime.datetime.now(datetime.timezone.utc).date()

rows = ["| Detection | Last proven | Age | Status | What happened |", "|---|---|---|---|---|"]
for e in sorted(entries, key=lambda e: e["proven"], reverse=True):
    proven = datetime.date.fromisoformat(e["proven"])
    days = (today - proven).days
    if days < 0:
        raise SystemExit(f"{e['id']}: proven date {e['proven']} is in the future")
    status = "Current" if days <= 30 else "Re-test due" if days <= 90 else "Stale"
    age = "today" if days == 0 else "1 day" if days == 1 else f"{days} days"
    rows.append(f"| [{e['id']}]({e['evidence']}) {e['name']} | {proven:%d %b %Y} | {age} | **{status}** | {e['what']} |")

block = "\n".join(rows) + f"\n\n<sub>Updated automatically {today:%d %b %Y}. Current: proven in the last 30 days. Re-test due: 31 to 90. Stale: over 90.</sub>"
readme = root / "README.md"
text = readme.read_text(encoding="utf-8")
pattern = re.compile(r"<!-- LEDGER:START -->.*?<!-- LEDGER:END -->", re.S)
if not pattern.search(text):
    raise SystemExit("ledger markers not found in README.md")
new = pattern.sub(lambda m: "<!-- LEDGER:START -->\n" + block + "\n<!-- LEDGER:END -->", text)
readme.write_text(new, encoding="utf-8")

"""Builds index.html (the live console) from data/*.json.

Usage:  python3 scraper/build.py
Reads:  data/accounts.json, data/signals.json, data/partners.json
Writes: index.html at the repo root (served by GitHub Pages)
"""
import json, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
acc = json.loads((ROOT / "data/accounts.json").read_text())
sig = json.loads((ROOT / "data/signals.json").read_text())
par = json.loads((ROOT / "data/partners.json").read_text())

# Who to reach first, by entry play (titles only; names are found per account at outreach time)
PERSONAS = {
    "Home-market chain": ["Corporate Director, Guest Experience (Spain HQ)", "Regional VP Operations, Asia / Middle East", "Chain CIO / Head of Digital"],
    "Expand an existing client": ["GM of the live Hoteligy property (reference call)", "Area / Cluster Director of Operations", "Regional IT Director"],
    "All-inclusive whitespace": ["VP Operations / All-Inclusive Product", "Group Director of F&B", "Director of Revenue & Upsell"],
    "Regional chain, Bangkok HQ": ["SVP Brand & Guest Experience (Bangkok HQ)", "Group Director of Technology", "VP Commercial / Loyalty"],
    "Destination resort": ["Destination GM / Estate Director", "Director of Transport & Recreation", "Head of IT, Integrated Resort"],
    "Regional resort chain": ["Regional VP Operations", "Director of Digital Guest Journey", "Cluster GM"],
    "Gulf flagship": ["Director of Rooms / Guest Services", "Group Director of F&B Outlets", "Director of IT & Innovation"],
    "Regional chain": ["VP Operations", "Corporate Director of IT", "Director of Guest Experience"],
}
for a in acc:
    a["personas"] = PERSONAS.get(a["play"], PERSONAS["Regional chain"])
    a["signals"] = [s for s in sig if a["name"].startswith(s["account"]) or s["account"] in a["name"][:30]]

data = dict(accounts=acc, partners=par, built=datetime.date.today().isoformat())
tpl = (ROOT / "scraper/template.html").read_text()
(ROOT / "index.html").write_text(tpl.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False)))
print("index.html written:", len(acc), "accounts,", len(sig), "signals")

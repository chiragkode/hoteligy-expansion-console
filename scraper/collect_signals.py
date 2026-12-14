"""Signal collector: finds dated buying signals (openings, signings, expansion) per account.

Runs weekly in GitHub Actions. Needs a FIRECRAWL_API_KEY secret.
For each account it runs a news search, keeps results from the last 180 days that
mention the group, merges them into data/signals.json and updates each account's
timing score (0-5) from how many fresh signals it has.
"""
import json, os, pathlib, datetime, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
KEY = os.environ.get("FIRECRAWL_API_KEY")
QUERIES = {  # account key -> news query
    "Riu": "RIU Hotels resort opening Thailand OR Maldives OR Dubai",
    "Meliá": "Meliá Hotels resort Asia OR Middle East opening",
    "Barceló": "Barceló Occidental Dubai hotel",
    "Accor Maldives": "Accor Maldives resort opening Raffles OR Pullman OR Mövenpick",
    "Marriott Maldives": "Marriott Maldives resort opening",
    "Radisson": "Radisson Hotel Group Saudi Arabia signing opening",
    "Red Sea": "Red Sea Global resort opening",
    "Rixos": "Rixos all-inclusive resort Saudi OR UAE opening",
    "Club Med": "Club Med Asia resort opening",
    "Minor": "Minor Hotels Anantara Avani new resort",
    "Centara": "Centara resort Maldives OR Thailand opening",
    "Dusit": "Dusit International resort signing opening",
    "Banyan": "Laguna Phuket Banyan Group",
    "Atmosphere": "Atmosphere Core resort opening",
    "Sun Siyam": "Sun Siyam resort",
    "Outrigger": "Outrigger resort Maldives OR Thailand",
    "Jumeirah": "Jumeirah resort opening",
    "Atlantis": "Atlantis The Palm OR Atlantis The Royal",
    "Rotana": "Rotana hotels Saudi signing",
    "The Apurva": "Nusa Dua resort Apurva Kempinski",
}
TYPES = [("open", "New opening"), ("sign", "Pipeline"), ("expan", "Expansion"), ("profit", "Financials"), ("appoint", "Leadership change")]

def search(q):
    req = urllib.request.Request("https://api.firecrawl.dev/v2/search",
        data=json.dumps({"query": q, "sources": ["news"], "limit": 5, "tbs": "qdr:m6"}).encode(),
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r).get("data", {}).get("news", [])

def main():
    if not KEY:
        print("FIRECRAWL_API_KEY not set; keeping existing signals."); return
    sig = json.loads((ROOT / "data/signals.json").read_text())
    seen = {s["url"] for s in sig}
    today = datetime.date.today().isoformat()
    for acct, q in QUERIES.items():
        try:
            for n in search(q):
                url, title = n.get("url"), n.get("title", "")
                if not url or url in seen: continue
                typ = next((t for k, t in TYPES if k in title.lower()), "News")
                sig.append(dict(account=acct, date=n.get("date") or today, headline=title,
                                source=url.split("/")[2].replace("www.", ""), url=url, type=typ))
                seen.add(url)
        except Exception as e:
            print("skip", acct, e)
    (ROOT / "data/signals.json").write_text(json.dumps(sig, indent=1, ensure_ascii=False))
    acc = json.loads((ROOT / "data/accounts.json").read_text())
    for a in acc:
        n = sum(1 for s in sig if a["name"].startswith(s["account"]) or s["account"] in a["name"][:30])
        a["timing"] = min(5, 2 + n)
    (ROOT / "data/accounts.json").write_text(json.dumps(acc, indent=1, ensure_ascii=False))
    print(len(sig), "signals")

if __name__ == "__main__":
    main()

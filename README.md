# Hoteligy Expansion Console: Asia & Middle East

**Live:** https://chiragkode.github.io/hoteligy-expansion-console/

An account intelligence console that finds where Hoteligy's resort operating system fits next in Thailand, the Maldives, Indonesia, the UAE and Saudi Arabia.

- **20 resort groups ranked** by fit (resort format, all-inclusive or outlet-heavy stays, link to a live Hoteligy client, reach from Bangkok, multi-property rollout) and timing (dated news signals).
- **Live re-weighting:** sliders re-rank the list in the browser.
- **Account drawer:** why Hoteligy wins, modules to lead with, reference client, buying committee and a three-touch opener.
- **Signal feed** of openings, signings and expansion news, with sources.
- **Market map, partner gaps** (LINE, Thai gateways, Mews, OPERA resellers) and a **90-day plan**.
- **Export CSV** for a CRM import.

## How it works
```
data/accounts.json        accounts and 0-5 factor scores
data/signals.json         dated signals with source links
scraper/collect_signals.py  news collector (Firecrawl API), updates timing scores
scraper/build.py          renders index.html from the data
.github/workflows/refresh.yml  reruns both every Monday
```
Run locally: `python3 scraper/build.py`, then open `index.html`.

Built by Chirag Kode as a working sample for the SDR, Asia & Middle East role. Public sources only; not an official Hoteligy document.

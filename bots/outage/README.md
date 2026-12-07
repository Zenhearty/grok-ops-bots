# Cloud & Data Center Outage Alerts (`--bot outage`)

Watches official status pages and X via Grok Live Search and produces a sourced outage alert digest for hyperscalers and large data centers, with status, region and an operator note.

## Run it

```bash
python3 bot.py --bot outage --demo   # fixture, no API key
python3 bot.py --bot outage          # live (needs XAI_API_KEY)
```

From the repo root. This folder is self-contained: `__init__.py` holds the prompt spec, `fixture.json` the demo fixture.

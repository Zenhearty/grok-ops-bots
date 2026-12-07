# Standout Posts — Data Center & AI Infrastructure (`--bot viral`)

Finds posts in a niche getting outsized views vs follower count. Metrics come only from the Grok search response — the prompt forbids inventing or estimating any metric, and posts without metrics in the response are omitted.

## Run it

```bash
python3 bot.py --bot viral --demo   # fixture, no API key
python3 bot.py --bot viral          # live (needs XAI_API_KEY)
```

From the repo root. This folder is self-contained: `__init__.py` holds the prompt spec, `fixture.json` the demo fixture.

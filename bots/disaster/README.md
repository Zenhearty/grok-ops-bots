# Japan Disaster Information (English) (`--bot disaster`)

Produces an English summary of a Japan earthquake or typhoon event using official sources only (JMA, NHK, government, transport operators) — magnitude/areas/transport/guidance, never speculation.

## Run it

```bash
python3 bot.py --bot disaster --demo   # fixture, no API key
python3 bot.py --bot disaster          # live (needs XAI_API_KEY)
```

From the repo root. This folder is self-contained: `__init__.py` holds the prompt spec, `fixture.json` the demo fixture.

# Japan Deals & Shareholder-Benefit Deadlines (`--bot deals`)

A verified digest of Japan price drops and shareholder-benefit (yutai) record-date deadlines. Every item needs price + source + date; a discount is never claimed unless the source states it.

## Run it

```bash
python3 bot.py --bot deals --demo   # fixture, no API key
python3 bot.py --bot deals          # live (needs XAI_API_KEY)
```

From the repo root. This folder is self-contained: `__init__.py` holds the prompt spec, `fixture.json` the demo fixture.

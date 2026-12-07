# grok-ops-bots

Six bots for data-center operations and Japan-focused information, built on
**Grok Live Search** (xAI API) — one copy-paste profile collection plus five
Python search bots, in a single monorepo.

The common thread: every bot is grounded in sources, and every
prompt forbids inventing facts, numbers, prices or metrics.

> **Just want to see it?** Run the [demo mode](#demo-mode-no-api-key) — no API
> key needed — or read the finished demo outputs in [examples/](examples/).

## The six bots

| # | Bot | Kind | What it does |
|---|-----|------|--------------|
| 1 | [Ops Bot Profiles](bots/README.md) | Copy-paste Markdown profiles | 14 ready-to-use Grok Bot profiles for DC/IT ops: RCA summarizer, shift handover, timeline builder, outage comms (EN/JP), change-risk reviewer, post-mortem coach, vendor email drafter, alarm triage, MOP checker, report translator, capacity summarizer, STAR story builder, daily briefing |
| 2 | [Outage Bot](bots/outage/) | Python + Live Search | Sourced outage alert digest for hyperscalers/cloud, with status, region and an operator note |
| 3 | [Japan Disaster Bot](bots/disaster/) | Python + Live Search | English summary of a Japan earthquake/typhoon — official sources only (JMA, NHK, government, operators), never speculation |
| 4 | [DC Jobs Bot](bots/jobs/) | Python + Live Search | New data-center jobs in Japan/APAC; salary bands only where a posting actually publishes them |
| 5 | [Viral Post Finder](bots/viral/) | Python + Live Search | Posts in a niche with outsized views vs follower count; metrics taken only from the search response, never invented |
| 6 | [Japan Deals Bot](bots/deals/) | Python + Live Search | Verified price drops and shareholder-benefit deadlines; price + source + date required, no discount claimed unless the source states it |

## Quick start

### The profiles (no code, no API key)

Open any file in [`bots/profiles/`](bots/profiles/), copy its instructions
into a Grok Bot, and paste your input. Each profile includes its purpose,
inputs, output format and safety rule (drafts only — a human approves before
anything is sent).

### The Python bots

```bash
git clone https://github.com/Zenhearty/grok-ops-bots.git
cd grok-ops-bots

cp .env.example .env   # then put your xAI API key in .env
python3 bot.py --bot outage            # live run → output/outage-YYYY-MM-DD.md
python3 bot.py --bot disaster --lang ja
```

Get an API key at [console.x.ai](https://console.x.ai).

### Demo mode (no API key)

Every Python bot ships a sample fixture, so the full pipeline runs offline:

```bash
python3 bot.py --bot outage --demo
python3 bot.py --bot disaster --demo
python3 bot.py --bot jobs --demo
python3 bot.py --bot viral --demo
python3 bot.py --bot deals --demo
python3 -m unittest discover -s tests
```

See [examples/](examples/) for demo outputs. **Honest note:** live runs need an xAI API
key and use Grok Live Search; demo mode renders bundled sample fixtures and
is not live data.

## Configuration

Priority: CLI flags > environment / `.env` > `config.json` > defaults.

| Setting | Where | Default | Meaning |
|---------|-------|---------|---------|
| API key | `XAI_API_KEY` env / `.env` | — | Required for live runs |
| Model | `XAI_MODEL` / `config.json` | `grok-4` | Model used |
| Language | `--lang` / `BOT_LANG` / `config.json` | `en` | `en` or `ja` |
| Focus / regions / niches | `config.json` under `bots.<name>` | per-bot defaults | What each bot searches for |

For the GitHub Actions workflow, add the key as a repository secret named
`XAI_API_KEY` (Settings → Secrets and variables → Actions). The workflow is
demo-safe: without the secret it runs the demo instead of failing.

## How it works

```
bots/profiles/*.md ── copy-paste ──> Grok Bot (no code)

bots/<name>/__init__.py  (prompt spec, per bot)
bots/<name>/fixture.json (demo fixture, per bot)
        │
        └─> bot.py ── xAI Responses API (web_search + x_search)
                     └─> output/<bot>-YYYY-MM-DD.md
```

**Monorepo, split-ready:** this is one repo for now, but each Python bot is
self-contained — its own folder with its own prompt spec, fixture and README,
and no imports from the other bots (they share only the runner/client in
`bot.py`). Any bot can be split into its own repo later in minutes by copying
its folder plus `bot.py`.

## Roadmap

- [x] 14 copy-paste ops profiles
- [x] Five Live Search bots with demo fixtures and tests
- [x] Demo-safe GitHub Actions workflow (daily, 07:30 JST)
- [ ] Split individual bots into their own repos if one takes off
- [ ] Delivery integrations (email / Slack / X posting) behind human approval
- [ ] Per-bot schedules instead of one daily run

## License

MIT — see [LICENSE](LICENSE). Changes are listed in [CHANGELOG](CHANGELOG.md).

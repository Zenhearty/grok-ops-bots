# Changelog

## v0.1.0 — 2026-12-07

- Initial release: one monorepo, six bots, zero dependencies
  (Python 3.10+ standard library only)
- Copy-paste Grok Bot profiles for DC/IT ops (`bots/profiles/`): 14 profiles
  including RCA Summarizer, Shift Handover, Incident Timeline Builder,
  Outage Comms Drafter (EN and JA), Change-Risk Reviewer, Post-Mortem Coach
  and Vendor Email Drafter — each with a drafts-only / no-invented-facts
  safety rule
- Five Grok Live Search bots behind one shared runner (`bot.py --bot
  <name>`): outage, disaster (official sources only), jobs (salary only
  where published), viral (metrics only from the search response) and
  deals (price + source + date verification)
- Split-ready structure: each Python bot is a self-contained package under
  `bots/<name>/` (prompt spec, fixture, README) sharing only the runner
- Demo mode for every bot from bundled fixtures — no API key needed
- Test suite (`tests/`, stdlib unittest) covering the bot registry, prompt
  building (including each bot's safety wording), fixtures and rendering
- Demo-safe GitHub Actions workflow (daily 07:30 JST): runs the demo when
  the `XAI_API_KEY` secret is unset instead of failing

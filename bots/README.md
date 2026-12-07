# The bots

Two kinds of bot live in this repo:

## 1. Copy-paste ops profiles (`profiles/`)

Markdown-only Grok Bot profiles for day-to-day data-center ops work. Open a
file, copy the instructions into a Grok Bot, paste your input. No code, no
API key. Every profile states its purpose, who it's for, the inputs it
expects, its output format, and the shared safety rule: **drafts only — a
human reviews and approves before anything is sent or acted on, and the bot
must never invent facts.**

| # | Profile | What it does |
|---|---------|--------------|
| 01 | [RCA Summarizer](profiles/01-rca-summarizer.md) | Raw incident notes → structured RCA draft |
| 02 | [Shift Handover](profiles/02-shift-handover.md) | Messy shift log → clean handover |
| 03 | [Incident Timeline Builder](profiles/03-incident-timeline-builder.md) | Unordered updates → chronological timeline |
| 04 | [Outage Comms Drafter (EN)](profiles/04-outage-comms-drafter-en.md) | Internal notes → English customer update draft |
| 05 | [Outage Comms Drafter (JA)](profiles/05-outage-comms-drafter-ja.md) | Notes → polite Japanese stakeholder update draft |
| 06 | [Change-Risk Reviewer](profiles/06-change-risk-reviewer.md) | Change plan → risks, gaps and questions |
| 07 | [Post-Mortem Coach](profiles/07-post-mortem-coach.md) | Timeline + RCA → blameless post-mortem draft |
| 08 | [Vendor Email Drafter](profiles/08-vendor-email-drafter.md) | Facts → ready-to-edit vendor email (EN/JP) |
| 09 | [Alarm Triage Assistant](profiles/09-alarm-triage-assistant.md) | Alarm flood → grouped, prioritised triage |
| 10 | [MOP Checker](profiles/10-mop-checker.md) | Procedure → missing steps and safety gaps |
| 11 | [Shift Report Translator (JA↔EN)](profiles/11-shift-report-translator.md) | Reports translated with numbers/tags kept exact |
| 12 | [Capacity Report Summarizer](profiles/12-capacity-report-summarizer.md) | Capacity figures → headroom and constraints |
| 13 | [STAR Story Builder](profiles/13-interview-story-builder.md) | Real experience → interview STAR story, no invented metrics |
| 14 | [Daily Briefing](profiles/14-daily-briefing.md) | Handover + planned work → morning briefing |

## 2. Live Search bots (Python, one folder each)

Each of these is a self-contained package: its prompt spec in `__init__.py`,
its demo fixture in `fixture.json`, and its own README. They share only the
runner/client in `../bot.py` and import nothing from each other, so any one
of them can be split into its own repo later by copying its folder plus
`bot.py`.

| Bot | Folder | What it does |
|-----|--------|--------------|
| outage | [outage/](outage/) | Hyperscaler/cloud outage alert digest |
| disaster | [disaster/](disaster/) | Japan earthquake/typhoon summary in English, official sources only |
| jobs | [jobs/](jobs/) | Japan/APAC data-center jobs; salary only where published |
| viral | [viral/](viral/) | Standout X posts in a niche; metrics only from the search response |
| deals | [deals/](deals/) | Verified Japan price drops and shareholder-benefit deadlines |

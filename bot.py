#!/usr/bin/env python3
"""grok-ops-bots — five Grok Live Search bots for data-center ops, Japan
information, jobs, standout posts and verified deals.

One shared runner, five bots, selected with --bot:

    outage    hyperscaler / cloud outage alert digest
    disaster  Japan earthquake & typhoon summary in English (official sources only)
    jobs      data-center jobs in Japan / APAC, salary bands only where published
    viral     posts in a niche getting outsized views vs follower count
    deals     verified Japan price drops and shareholder-benefit deadlines

Usage:
    python3 bot.py --bot outage            # live run (needs XAI_API_KEY)
    python3 bot.py --bot outage --demo     # render from the bundled fixture
    python3 bot.py --bot jobs --lang ja    # Japanese output where supported

Configuration, in priority order: CLI flags > environment variables / .env
file > config.json > built-in defaults.

    XAI_API_KEY   your xAI API key (https://console.x.ai)
    XAI_MODEL     model name, default: grok-4
    BOT_LANG      "en" (default) or "ja"

The copy-paste Grok Bot profiles for day-to-day DC ops work live in bots/profiles/
as Markdown — they need no code at all.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import urllib.request
import urllib.error

API_URL = "https://api.x.ai/v1/responses"
DEFAULT_MODEL = "grok-4"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

COMMON_RULES = """Rules that apply to every item:
- Only include items you actually found in search results. Never invent facts,
  numbers, prices, dates or metrics.
- Every item must carry the source link it came from.
- If you cannot verify an item, omit it rather than guessing.
- Output Markdown only, no preamble.
"""

BOT_NAMES = ["outage", "disaster", "jobs", "viral", "deals"]


def _load_specs() -> dict:
    """Load each bot's SPEC from its own self-contained package under bots/.

    Each bot lives in bots/<name>/ with its own __init__.py (prompt spec),
    fixture.json and README.md, and imports nothing from the other bots —
    so any bot can be split into its own repo by copying its folder plus
    this shared runner/client.
    """
    import importlib
    specs = {}
    for name in BOT_NAMES:
        module = importlib.import_module(f"bots.{name}")
        specs[name] = module.SPEC
    return specs


BOTS: dict[str, dict] = _load_specs()

PROMPT_TEMPLATE = """You are running the "{title}" bot for a critical-environment
engineer working in hyperscale data centers in Japan.

Search the web and X for: {focus} (today is {date}).

{instructions}

Write in {language}.

{common_rules}"""


# --------------------------------------------------------------------------
# Configuration
# --------------------------------------------------------------------------

def load_dotenv(path: str = ".env") -> None:
    """Minimal .env loader (KEY=VALUE per line); real env vars win."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def load_config() -> dict:
    """Read config.json if present; fall back to built-in defaults."""
    config = {"model": DEFAULT_MODEL, "language": "en", "bots": {}}
    path = os.path.join(BASE_DIR, "config.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            config.update(json.load(fh))
    return config


# --------------------------------------------------------------------------
# Grok API
# --------------------------------------------------------------------------

def build_prompt(bot: str, today: dt.date, language: str, focus: str | None = None) -> str:
    spec = BOTS[bot]
    return PROMPT_TEMPLATE.format(
        title=spec["title"],
        focus=focus or spec["focus"],
        date=today.isoformat(),
        instructions=spec["instructions"],
        language="Japanese" if language == "ja" else "English",
        common_rules=COMMON_RULES,
    )


def call_grok(api_key: str, model: str, prompt: str) -> str:
    """Call the xAI Responses API with web_search + x_search (Grok Live Search)."""
    payload: dict = {
        "model": model,
        "input": [{"role": "user", "content": prompt}],
        "tools": [{"type": "web_search"}, {"type": "x_search"}],
    }
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"xAI API error {exc.code}: {body}") from exc

    parts: list[str] = []
    for item in data.get("output", []):
        if item.get("type") != "message":
            continue
        for content in item.get("content", []):
            if content.get("type") == "output_text":
                parts.append(content.get("text", ""))
    if not parts and isinstance(data.get("output_text"), str):
        parts.append(data["output_text"])
    text = "\n".join(p for p in parts if p).strip()
    if not text:
        raise SystemExit("xAI API returned no text output.")
    return text


# --------------------------------------------------------------------------
# Fixtures & rendering
# --------------------------------------------------------------------------

def load_fixture(bot: str) -> str:
    """Return the body Markdown from a bot's bundled demo fixture."""
    path = os.path.join(BASE_DIR, "bots", bot, "fixture.json")
    with open(path, encoding="utf-8") as fh:
        fixture = json.load(fh)
    body = fixture.get("body_markdown", "")
    if not body.strip():
        raise SystemExit(f"Fixture {path} has no body_markdown.")
    return body


def render_output(bot: str, body_md: str, today: dt.date, model: str,
                  demo: bool = False) -> str:
    header = f"# {BOTS[bot]['title']} — {today.isoformat()}\n"
    note = "\n> Demo output rendered from a bundled fixture (not live search).\n" if demo else ""
    footer = f"\n\n---\nGenerated by grok-ops-bots ({bot}) using {model} with Grok Live Search.\n"
    return header + note + "\n" + body_md.strip() + footer


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bot", required=True, choices=sorted(BOTS),
                        help="which bot to run")
    parser.add_argument("--demo", action="store_true",
                        help="render from the bot's bundled fixture (no API key needed)")
    parser.add_argument("--lang", choices=["en", "ja"], default=None,
                        help="output language (overrides config and BOT_LANG)")
    parser.add_argument("--out-dir", default="output",
                        help="directory for output files (default: output/)")
    args = parser.parse_args(argv)

    load_dotenv()
    config = load_config()
    today = dt.date.today()
    model = os.environ.get("XAI_MODEL", config["model"])
    language = args.lang or os.environ.get("BOT_LANG", config["language"])
    bot_cfg = config.get("bots", {}).get(args.bot, {})
    focus = bot_cfg.get("focus") if isinstance(bot_cfg, dict) else None

    if args.demo:
        body = load_fixture(args.bot)
        output = render_output(args.bot, body, today, model, demo=True)
    else:
        api_key = os.environ.get("XAI_API_KEY", "")
        if not api_key:
            print("XAI_API_KEY is not set. Get a key at https://console.x.ai "
                  "and put it in .env (see .env.example), or run with --demo.",
                  file=sys.stderr)
            return 2
        body = call_grok(api_key, model, build_prompt(args.bot, today, language, focus))
        output = render_output(args.bot, body, today, model)

    os.makedirs(args.out_dir, exist_ok=True)
    path = os.path.join(args.out_dir, f"{args.bot}-{today.isoformat()}.md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(output)
    print(f"Wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

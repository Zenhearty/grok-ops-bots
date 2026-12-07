"""Self-contained bot package: viral.

Everything this bot needs lives in this folder — its prompt spec
(SPEC below), its demo fixture (fixture.json) and its README.md —
so the bot can be split into its own repo later by copying this
folder and the shared runner/client in ../../bot.py.
"""

SPEC = {
    "name": 'viral',
    "title": 'Standout Posts — Data Center & AI Infrastructure',
    "focus": "posts on X in the data-center / AI-infrastructure niche from the last 24 hours that are getting outsized attention relative to the author's follower count",
    "instructions": "For each post: a bold headline summarising the post, the author's handle, the view count and follower count EXACTLY as they appear in the search response — never invent, round up or estimate a metric that is not in the response; omit any post whose metrics are not shown. Add one line on why the post is resonating, the ratio of views to followers as stated or directly computed from the two stated numbers, and the link to the post. Note: all metrics in this bot come from the Grok search response itself; this tool does not scrape X directly.",
}

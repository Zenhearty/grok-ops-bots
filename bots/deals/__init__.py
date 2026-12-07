"""Self-contained bot package: deals.

Everything this bot needs lives in this folder — its prompt spec
(SPEC below), its demo fixture (fixture.json) and its README.md —
so the bot can be split into its own repo later by copying this
folder and the shared runner/client in ../../bot.py.
"""

SPEC = {
    "name": 'deals',
    "title": 'Japan Deals & Shareholder-Benefit Deadlines',
    "focus": 'verified price drops on notable products in Japan and upcoming shareholder-benefit (kabunushi yutai) record-date deadlines for Japanese listed companies',
    "instructions": 'For each item: a bold headline, the price or benefit exactly as the source states it, the date the source was published or checked, and the source link. Never claim a discount, percentage saving or benefit that is not stated in the source, and never present an old price as current. For shareholder benefits, state the record date and the minimum shares exactly as the source gives them. If a price cannot be dated, omit the item.',
}

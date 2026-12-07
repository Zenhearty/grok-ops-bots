"""Self-contained bot package: outage.

Everything this bot needs lives in this folder — its prompt spec
(SPEC below), its demo fixture (fixture.json) and its README.md —
so the bot can be split into its own repo later by copying this
folder and the shared runner/client in ../../bot.py.
"""

SPEC = {
    "name": 'outage',
    "title": 'Cloud & Data Center Outage Alerts',
    "focus": 'active or recently resolved outages and major incidents affecting hyperscalers and cloud providers (Microsoft Azure, AWS, Google Cloud, Oracle Cloud) and large data centers, especially anything touching Japan / APAC regions',
    "instructions": 'For each incident: a bold headline naming the provider and region, the status (investigating / identified / monitoring / resolved), the start time if the source states it, a 2-3 sentence impact summary, and the source link — prefer the provider\'s official status page over social posts. End with a one-line "Operator note" on what a data-center operator should watch next. If there are no real incidents in the window, say so in one line.',
}

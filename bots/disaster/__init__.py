"""Self-contained bot package: disaster.

Everything this bot needs lives in this folder — its prompt spec
(SPEC below), its demo fixture (fixture.json) and its README.md —
so the bot can be split into its own repo later by copying this
folder and the shared runner/client in ../../bot.py.
"""

SPEC = {
    "name": 'disaster',
    "title": 'Japan Disaster Information (English)',
    "focus": 'the most significant earthquake or typhoon event in Japan in the last 24 hours',
    "instructions": "Use ONLY official sources: Japan Meteorological Agency (JMA), NHK, Japanese government / municipal announcements, and the transport operators themselves (JR companies, airlines, expressway operators). Never use anonymous social posts as the basis for a fact, and never speculate about damage, casualties or forecasts beyond what the official source states. Structure: a bold headline; magnitude / storm details exactly as the official source gives them; affected areas; transport status (rail, air, expressways) with each operator named; official guidance in the source's own terms; and the source link for each section. If there was no significant event, say so in one line.",
}

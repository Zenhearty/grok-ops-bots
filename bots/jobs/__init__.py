"""Self-contained bot package: jobs.

Everything this bot needs lives in this folder — its prompt spec
(SPEC below), its demo fixture (fixture.json) and its README.md —
so the bot can be split into its own repo later by copying this
folder and the shared runner/client in ../../bot.py.
"""

SPEC = {
    "name": 'jobs',
    "title": 'Data Center Jobs — Japan / APAC',
    "focus": 'newly posted data-center operations, facilities, critical-environment and construction roles in Japan and APAC (Singapore, Australia, Hong Kong)',
    "instructions": 'For each role: a bold headline with job title and company, location, employer type (operator / hyperscaler / recruiter) if stated, and the source link to the posting. State a salary band ONLY where the posting or a named aggregator page for that exact posting actually publishes one — write "salary not published" otherwise, and never estimate or infer pay. Prefer manager and senior roles; flag the level (IC / manager / senior manager) where the posting states it.',
}

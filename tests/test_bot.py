"""Tests for the grok-ops-bots shared runner. Stdlib unittest only.

Run:  python3 -m unittest discover -s tests
"""

import datetime as dt
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bot  # noqa: E402

TODAY = dt.date(2026, 12, 7)
ALL_BOTS = ["outage", "disaster", "jobs", "viral", "deals"]


class RegistryTests(unittest.TestCase):
    def test_all_five_bots_registered(self):
        self.assertEqual(sorted(bot.BOTS), sorted(ALL_BOTS))
        for name in ALL_BOTS:
            spec = bot.BOTS[name]
            self.assertEqual(spec["name"], name)
            self.assertTrue(spec["title"])
            self.assertTrue(spec["focus"])
            self.assertTrue(spec["instructions"])


class PromptTests(unittest.TestCase):
    def test_prompt_includes_title_focus_and_date(self):
        prompt = bot.build_prompt("outage", TODAY, "en")
        self.assertIn(bot.BOTS["outage"]["title"], prompt)
        self.assertIn("2026-12-07", prompt)
        self.assertIn("Never invent", prompt)

    def test_prompt_japanese_language(self):
        prompt = bot.build_prompt("jobs", TODAY, "ja")
        self.assertIn("Japanese", prompt)

    def test_prompt_focus_override(self):
        prompt = bot.build_prompt("viral", TODAY, "en", focus="custom niche focus")
        self.assertIn("custom niche focus", prompt)

    def test_disaster_prompt_requires_official_sources(self):
        prompt = bot.build_prompt("disaster", TODAY, "en")
        self.assertIn("ONLY official sources", prompt)
        self.assertIn("never speculate", prompt)

    def test_jobs_prompt_forbids_estimating_pay(self):
        prompt = bot.build_prompt("jobs", TODAY, "en")
        self.assertIn("never estimate or infer pay", prompt)

    def test_viral_prompt_forbids_inventing_metrics(self):
        prompt = bot.build_prompt("viral", TODAY, "en")
        self.assertIn("never invent", prompt.lower().replace("Never invent", "never invent"))
        self.assertIn("search response", prompt)

    def test_deals_prompt_requires_source_stated_discount(self):
        prompt = bot.build_prompt("deals", TODAY, "en")
        self.assertIn("not stated in the source", prompt)


class FixtureTests(unittest.TestCase):
    def test_every_bot_fixture_loads_and_is_labelled(self):
        for name in ALL_BOTS:
            body = bot.load_fixture(name)
            self.assertTrue(body.strip(), name)
            self.assertIn("fixture", body.lower(), name)

    def test_bot_packages_are_self_contained(self):
        base = os.path.join(os.path.dirname(__file__), "..", "bots")
        for name in ALL_BOTS:
            for fname in ("__init__.py", "fixture.json", "README.md"):
                self.assertTrue(os.path.exists(os.path.join(base, name, fname)),
                                f"{name}/{fname} missing")


class RenderTests(unittest.TestCase):
    def test_render_has_header_and_footer(self):
        out = bot.render_output("outage", "Body text.", TODAY, "grok-4")
        self.assertTrue(out.startswith("# Cloud & Data Center Outage Alerts — 2026-12-07"))
        self.assertIn("Grok Live Search", out)
        self.assertNotIn("Demo output", out)

    def test_render_demo_is_labelled(self):
        out = bot.render_output("jobs", "Body text.", TODAY, "grok-4", demo=True)
        self.assertIn("Demo output", out)


class ProfileTests(unittest.TestCase):
    def test_profiles_exist_with_safety_rule(self):
        profiles_dir = os.path.join(os.path.dirname(__file__), "..", "bots", "profiles")
        files = [f for f in os.listdir(profiles_dir) if f.endswith(".md")]
        self.assertGreaterEqual(len(files), 12)
        for fname in files:
            with open(os.path.join(profiles_dir, fname), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("## Safety rule", text, fname)
            self.assertIn("Copy-paste instructions", text, fname)


if __name__ == "__main__":
    unittest.main()

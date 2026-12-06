"""Unit tests for scripts/datamuse_probe.py (no network access)."""

from __future__ import annotations

import io
import os
import sys
import unittest
import urllib.error
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "scripts")))
import datamuse_probe as probe


class TestHelpers(unittest.TestCase):
    def test_normalize_folds_accents(self):
        self.assertEqual(probe.normalize("café"), "cafe")
        self.assertEqual(probe.normalize("CAFÉ"), "cafe")
        self.assertEqual(probe.normalize("naïve"), "naive")
        self.assertEqual(probe.normalize("---"), "")
        self.assertEqual(probe.normalize("404"), "")

    def test_is_trivial_variant_keeps_near_swaps_and_drops_prefix_derivations(self):
        self.assertFalse(probe.is_trivial_variant("clout", "cloud"))
        self.assertFalse(probe.is_trivial_variant("crowd", "crown"))
        self.assertFalse(probe.is_trivial_variant("scald", "scale"))

        self.assertTrue(probe.is_trivial_variant("refilling", "fill"))
        self.assertTrue(probe.is_trivial_variant("refilling", "filling"))
        self.assertTrue(probe.is_trivial_variant("unplugged", "plug"))
        self.assertTrue(probe.is_trivial_variant("unplugged", "plugged"))
        self.assertTrue(probe.is_trivial_variant("disagree", "agree"))
        self.assertTrue(probe.is_trivial_variant("outperform", "perform"))

    def test_domain_markers_parenthetical_word_boundaries_only(self):
        self.assertNotIn("archaic", probe.DOMAIN_MARKERS)
        self.assertNotIn("obsolete", probe.DOMAIN_MARKERS)
        self.assertNotIn("heraldry", probe.DOMAIN_MARKERS)

        self.assertFalse(probe.has_domain_marker("n\ta sharp curved claw of a bird"))
        self.assertFalse(probe.has_domain_marker("n\t(claw) a sharp nail"))
        self.assertFalse(probe.has_domain_marker("n\ta rule of law in court"))
        self.assertFalse(probe.has_domain_marker("n\t(archaic) an old term"))
        self.assertFalse(probe.has_domain_marker("n\t(obsolete) an unused sense"))
        self.assertFalse(probe.has_domain_marker("n\t(heraldry) a shield charge"))

        self.assertTrue(probe.has_domain_marker("n\t(law) a binding legal rule"))
        self.assertTrue(probe.has_domain_marker("n\t(card games, slang) a winning hand"))

    def test_extract_defs_requires_exact_normalized_word_match(self):
        mismatched = [{"word": "leader", "defs": ["n\tone who leads", "v\tto guide"]}]
        matched = [{"word": "Café", "defs": ["n\ta coffeehouse", "n\t(informal) a bistro"]}]
        self.assertEqual(probe.extract_defs(mismatched, "lead"), [])
        self.assertEqual(len(probe.extract_defs(matched, "cafe")), 2)


class TestFetchRetry(unittest.TestCase):
    def test_fetch_json_retries_once_on_429(self):
        err = urllib.error.HTTPError("https://api.datamuse.com/words", 429, "Too Many Requests", {}, None)
        fake_resp = mock.MagicMock()
        fake_resp.__enter__.return_value.read.return_value = b'[{"word": "ok"}]'

        with mock.patch("urllib.request.urlopen", side_effect=[err, fake_resp]) as mock_open, \
             mock.patch("time.sleep") as mock_sleep:
            result = probe.fetch_json("https://api.datamuse.com/words?sl=test")

        self.assertEqual(result, [{"word": "ok"}])
        self.assertEqual(mock_open.call_count, 2)
        mock_sleep.assert_called_once_with(1)

    def test_fetch_json_retries_once_on_timeout_then_returns_none(self):
        with mock.patch("urllib.request.urlopen", side_effect=TimeoutError("timed out")) as mock_open, \
             mock.patch("time.sleep") as mock_sleep:
            result = probe.fetch_json("https://api.datamuse.com/words?sl=test")

        self.assertIsNone(result)
        self.assertEqual(mock_open.call_count, 2)
        mock_sleep.assert_called_once_with(1)


class TestMainCLI(unittest.TestCase):
    def _run_main(self, argv, mock_fetch):
        out = io.StringIO()
        err = io.StringIO()
        with mock.patch.object(probe, "fetch_json", side_effect=mock_fetch), \
             redirect_stdout(out), \
             redirect_stderr(err):
            code = probe.main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_drops_empty_normalizing_handle_with_stderr_note(self):
        def fake_fetch(url, headers=None):
            return []

        code, stdout, stderr = self._run_main(
            ["--handle=---", "--handle", "404", "--handle", "lead"], fake_fetch
        )
        self.assertEqual(code, 0)
        self.assertIn("---", stderr)
        self.assertIn("404", stderr)
        self.assertNotIn("- --- ->", stdout)
        self.assertNotIn("- 404 ->", stdout)

    def test_only_empty_handle_exits_1(self):
        code, _stdout, stderr = self._run_main(["--handle=---"], lambda url, headers=None: [])
        self.assertEqual(code, 1)
        self.assertIn("---", stderr)

    def test_failed_request_appears_in_warnings_and_partial_success_exits_0(self):
        def fake_fetch(url, headers=None):
            if "rel_cns=lead" in url:
                return None
            return []

        code, stdout, _stderr = self._run_main(["--handle", "lead"], fake_fetch)
        self.assertEqual(code, 0)
        self.assertIn("WARNINGS:", stdout)
        self.assertIn("cns:lead", stdout)

    def test_all_failed_requests_exit_2(self):
        code, stdout, _stderr = self._run_main(["--handle", "lead"], lambda url, headers=None: None)
        self.assertEqual(code, 2)
        self.assertIn("DATAMUSE UNREACHABLE", stdout)

    def test_homophones_tagged_and_ordered_before_near_misses(self):
        def fake_fetch(url, headers=None):
            if "rel_hom=lead" in url:
                return [{"word": "led", "tags": ["f:5.0"]}]
            if "sl=lead" in url:
                return [
                    {"word": "read", "tags": ["f:90.0"]},
                    {"word": "led", "tags": ["f:5.0"]},
                    {"word": "lead pipe", "tags": ["f:2.0"]},
                    {"word": "lead singer", "tags": ["f:15.0"]},
                ]
            return []

        code, stdout, _stderr = self._run_main(["--handle", "lead"], fake_fetch)
        self.assertEqual(code, 0)

        sound_section = stdout.split("SOUND-ALIKES")[1]
        self.assertIn("led (5) (homophone)", sound_section)
        self.assertLess(sound_section.index("led (5) (homophone)"), sound_section.index("read (90)"))

        phrase_section = stdout.split("PHRASE COLLISIONS")[1].split("COMPOUND EMBEDDINGS")[0]
        self.assertLess(phrase_section.index("lead singer"), phrase_section.index("lead pipe"))

    def test_multiword_handle_probes_content_words_for_def_and_hom(self):
        seen_urls = []

        def fake_fetch(url, headers=None):
            seen_urls.append(url)
            if "sp=brew&md=d" in url:
                return [{"word": "brew", "defs": ["n\ta drink", "v\tto foment"]}]
            if "rel_hom=brew" in url:
                return [{"word": "broo", "tags": ["f:3.0"]}]
            return []

        code, stdout, _stderr = self._run_main(["--handle", "cold brew"], fake_fetch)
        self.assertEqual(code, 0)
        self.assertTrue(any("sp=cold&md=d" in u for u in seen_urls))
        self.assertTrue(any("sp=brew&md=d" in u for u in seen_urls))
        self.assertTrue(any("rel_hom=cold" in u for u in seen_urls))
        self.assertTrue(any("rel_hom=brew" in u for u in seen_urls))
        self.assertIn("cold brew [brew]", stdout)
        self.assertIn("broo (3) (homophone)", stdout)

    def test_idioms_flag_fetches_bgb_bga_and_orders_after_phrase_collisions(self):
        seen_urls = []

        def fake_fetch(url, headers=None):
            seen_urls.append(url)
            if "rel_bgb=root" in url:
                return [
                    {"word": "square", "tags": ["f:30.0"]},
                    {"word": "take", "tags": ["f:50.0"]},
                    {"word": "deep", "tags": ["f:10.0"]},
                    {"word": "grass", "tags": ["f:12.0"]},
                    {"word": "tap", "tags": ["f:8.0"]},
                ]
            if "rel_bga=root" in url:
                return [
                    {"word": "canal", "tags": ["f:25.0"]},
                    {"word": "beer", "tags": ["f:40.0"]},
                    {"word": "cause", "tags": ["f:60.0"]},
                    {"word": "system", "tags": ["f:20.0"]},
                    {"word": "cellar", "tags": ["f:5.0"]},
                ]
            return []

        code, stdout, _stderr = self._run_main(["--handle", "root", "--idioms"], fake_fetch)
        self.assertEqual(code, 0)
        self.assertTrue(any("rel_bgb=root&max=10&md=f" in u for u in seen_urls))
        self.assertTrue(any("rel_bga=root&max=10&md=f" in u for u in seen_urls))

        phrase_idx = stdout.index("PHRASE COLLISIONS")
        idiom_idx = stdout.index("IDIOM HOOKS (phrases the word lives inside):")
        compound_idx = stdout.index("COMPOUND EMBEDDINGS")
        self.assertLess(phrase_idx, idiom_idx)
        self.assertLess(idiom_idx, compound_idx)

        idiom_line = stdout[idiom_idx:compound_idx].splitlines()[1]
        hooks = [h.strip() for h in idiom_line.split("->", 1)[1].split(",")]
        self.assertEqual(len(hooks), 8)
        self.assertEqual(hooks[0], "root cause")
        self.assertEqual(hooks[1], "take root")
        self.assertEqual(hooks[2], "root beer")

    def test_idiom_hooks_skip_function_words(self):
        def fake_fetch(url, headers=None):
            if "rel_bgb=" in url:
                return [{"word": "of", "tags": ["f:900.0"]}, {"word": "dark", "tags": ["f:40.0"]}]
            if "rel_bga=" in url:
                return [{"word": "is", "tags": ["f:800.0"]}, {"word": "cover", "tags": ["f:30.0"]}]
            if "sl=" in url:
                return []
            return []

        code, stdout, _stderr = self._run_main(["--handle", "cloud", "--idioms"], fake_fetch)
        self.assertEqual(code, 0)
        self.assertIn("cloud -> dark cloud, cloud cover", stdout)
        self.assertNotIn("of cloud", stdout)

    def test_derivations_are_trivial_variants(self):
        self.assertTrue(probe.is_trivial_variant("cloudy", "cloud"))
        self.assertTrue(probe.is_trivial_variant("cloudless", "cloud"))
        self.assertFalse(probe.is_trivial_variant("clout", "cloud"))


if __name__ == "__main__":
    unittest.main()

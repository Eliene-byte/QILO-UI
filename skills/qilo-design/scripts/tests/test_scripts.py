#!/usr/bin/env python3
"""Self-tests for the QILO skill scripts.

Run:  python3 scripts/tests/test_scripts.py
      python3 -m unittest discover -s scripts/tests -v

Covers the properties the skill depends on:
  · OKLCH color math round-trips and contrast matches WCAG
  · theme.py auto-corrects failing pairs in every world, both modes
  · slopscan detects the canonical critical defects and passes clean pages
  · craft_check separates a slop page from a crafted page
  · the skill itself validates against the Agent Skills spec
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent      # skills/qilo-design
SCRIPTS = ROOT / "scripts"
FIXTURE_SLOP = SCRIPTS / "tests" / "slop-fixture.html"
TEMPLATE = ROOT / "assets" / "template.html"
EXAMPLE = ROOT / "examples" / "casa-amora.html"
CALIBRATION = ROOT / "examples" / "before-after.html"

sys.path.insert(0, str(SCRIPTS))
import theme  # noqa: E402
import slopscan  # noqa: E402
import craft_check  # noqa: E402


def run(script: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPTS / script), *args],
                          capture_output=True, text=True, cwd=str(ROOT))


class ColorMath(unittest.TestCase):
    def test_round_trip(self) -> None:
        for hex_value in ("#C6F24E", "#6E1E23", "#0E1414", "#F3EDE4", "#1E3EC8", "#000000", "#FFFFFF"):
            L, C, h = theme.rgb_to_oklch(theme.hex_to_rgb(hex_value))
            self.assertEqual(theme.oklch_hex(L, C, h).upper(), hex_value.upper(), hex_value)

    def test_known_oklch(self) -> None:
        # lime #C6F24E is a high-chroma yellow-green; hue must sit in 118–128
        _, C, h = theme.rgb_to_oklch(theme.hex_to_rgb("#C6F24E"))
        self.assertGreater(C, 0.15)
        self.assertTrue(118 <= h <= 128, h)

    def test_contrast_endpoints(self) -> None:
        self.assertAlmostEqual(theme.contrast_ratio("#FFFFFF", "#000000"), 21.0, places=1)
        self.assertAlmostEqual(theme.contrast_ratio("#000000", "#000000"), 1.0, places=2)
        self.assertAlmostEqual(theme.contrast_ratio("#17150F", "#F4F1EA"), 16.18, places=1)

    def test_gamut_reduction(self) -> None:
        # impossible chroma at this lightness must still render a valid hex
        hex_value = theme.oklch_hex(0.5, 0.9, 300)
        self.assertRegex(hex_value, r"^#[0-9A-F]{6}$")


class ThemeBuild(unittest.TestCase):
    def test_every_world_passes_aa_in_both_modes(self) -> None:
        for world in sorted(theme.WORLDS):
            palette = theme.WORLDS[world]
            for mode in ("light", "dark"):
                built = theme.build_palette(palette["ground"], palette["ink"], palette["accent"], mode)
                failures = [row for row in built["pairs"] if not row["pass"]]
                self.assertEqual(failures, [], f"{world}/{mode}: {failures}")

    def test_tokens_have_required_roles(self) -> None:
        built = theme.build_palette("#F4F1EA", "#17150F", "#8A5A2B", "light")
        for role in ("bg", "surface", "sunken", "border", "ink", "muted", "accent",
                     "accent-hover", "accent-ink", "focus", "semantic-success", "semantic-danger"):
            self.assertIn(role, built["tokens"])
            self.assertRegex(built["tokens"][role], r"^#[0-9A-F]{6}$")

    def test_cli_build_exit_zero(self) -> None:
        result = run("theme.py", "build", "--world", "oxblood-bone", "--mode", "dark")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--accent", result.stdout)

    def test_cli_scales(self) -> None:
        result = run("theme.py", "scales", "--ratio", "1.333", "--format", "json")
        self.assertEqual(result.returncode, 0)
        data = json.loads(result.stdout)
        self.assertEqual(len(data["space"]), 9)
        ratios = [step["px"] / data["type"][0]["px"] for step in data["type"]]
        # consecutive ratios must all be the same modular step
        steps = [ratios[i + 1] / ratios[i] for i in range(len(ratios) - 1)]
        for step in steps:
            self.assertAlmostEqual(step, 4 / 3, places=2)


class Slopscan(unittest.TestCase):
    def test_fixture_fails_strict(self) -> None:
        result = run("slopscan.py", str(FIXTURE_SLOP), "--strict")
        self.assertEqual(result.returncode, 1)
        # canonical slop fixture must trip at least 5 of the definitive tells
        hits = [code for code in ("A1a", "A1b", "B8", "F1", "G1", "G2", "E5b") if code in result.stdout]
        self.assertGreaterEqual(len(hits), 5, hits)

    def test_template_passes_strict(self) -> None:
        result = run("slopscan.py", str(TEMPLATE), "--strict")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_example_passes_strict(self) -> None:
        result = run("slopscan.py", str(EXAMPLE), "--strict")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_calibration_page_passes_strict(self) -> None:
        # intentional demo anti-patterns are exempted via qilo-demo-intentional
        result = run("slopscan.py", str(CALIBRATION), "--strict")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_json_shape(self) -> None:
        result = run("slopscan.py", str(FIXTURE_SLOP), "--json")
        data = json.loads(result.stdout)
        self.assertIn("summary", data)
        self.assertIn("findings", data)
        self.assertGreaterEqual(data["summary"]["critical"], 5)


class CraftCheck(unittest.TestCase):
    def test_template_high(self) -> None:
        result = run("craft_check.py", str(TEMPLATE), "--min-score", "88")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_example_high(self) -> None:
        result = run("craft_check.py", str(EXAMPLE), "--min-score", "88")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_slop_low(self) -> None:
        result = run("craft_check.py", str(FIXTURE_SLOP), "--json")
        data = json.loads(result.stdout)
        self.assertLess(data["score"], 40)

    def test_gap_between_slop_and_template(self) -> None:
        low = json.loads(run("craft_check.py", str(FIXTURE_SLOP), "--json").stdout)["score"]
        high = json.loads(run("craft_check.py", str(TEMPLATE), "--json").stdout)["score"]
        self.assertGreater(high - low, 50)


class Validation(unittest.TestCase):
    def test_skill_validates(self) -> None:
        result = run("validate_skill.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_every_referenced_file_exists(self) -> None:
        body = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        import re
        for ref in set(re.findall(r"(?:references|scripts|assets|examples|evals)/[\w./-]+", body)):
            self.assertTrue((ROOT / ref).exists(), ref)


if __name__ == "__main__":
    unittest.main(verbosity=2)

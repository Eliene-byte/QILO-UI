#!/usr/bin/env python3
"""QILO craft_check — static craft index (0-100) for HTML/CSS deliverables.

Complements the perceptual rubric (references/quality-rubric.md) with measurable
signals: token architecture, fluid type, type scale, states, accessibility,
reduced motion, responsive readiness, self-containment.

Usage:
  python3 craft_check.py site.html
  python3 craft_check.py site.html --min-score 85 --json

Exit code 1 when the index is below --min-score (default 80).
HTMLParser is used for structure; everything else is regex over CSS/markup.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

WEIGHTS = {
    "design_tokens": 14,
    "fluid_type": 4,
    "type_scale": 8,
    "spacing_scale": 8,
    "interactive_states": 10,
    "focus_visible": 6,
    "reduced_motion": 6,
    "semantics_landmarks": 8,
    "heading_integrity": 5,
    "input_labels": 5,
    "responsive": 10,
    "self_contained": 6,
    "head_meta": 6,
    "custom_easing": 4,
}

MAX = sum(WEIGHTS.values())  # 100


def _read(paths: list[Path]) -> tuple[str, str, str]:
    html_parts, css_parts = [], []
    for path in paths:
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix.lower() == ".css":
            css_parts.append(text)
        else:
            html_parts.append(text)
    html = "\n".join(html_parts)
    inline_css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S | re.I))
    css = inline_css + "\n" + "\n".join(css_parts)
    return html, css, inline_css + "\n".join(css_parts)


def evaluate(html: str, css: str, raw: str) -> dict[str, dict]:
    results: dict[str, dict] = {}

    def record(key: str, ratio: float, reason: str) -> None:
        ratio = max(0.0, min(1.0, ratio))
        results[key] = {"points": round(WEIGHTS[key] * ratio, 1), "max": WEIGHTS[key],
                        "ratio": round(ratio, 2), "reason": reason}

    # 1. design tokens
    tokens = re.findall(r"--([\w-]+)\s*:", css)
    roles = {"bg", "surface", "ink", "accent", "border"}
    token_names = set(t.lower() for t in tokens)
    found_roles = {role for role in roles if any(role in name for name in token_names)}
    var_uses = len(re.findall(r"var\(--", css))
    ratio = min(1.0, len(tokens) / 18) * 0.6 + (len(found_roles) / len(roles)) * 0.2 + min(1.0, var_uses / 25) * 0.2
    record("design_tokens", ratio,
           f"{len(tokens)} custom properties, roles {len(found_roles)}/{len(roles)}, {var_uses} var() uses")

    # 2. fluid type
    clamps = len(re.findall(r"clamp\(", css))
    record("fluid_type", min(1.0, clamps / 4), f"{clamps} clamp() declarations")

    # 3. type scale
    #    Resolve var()/clamp() indirection against px|rem token declarations.
    name_to_px: dict[str, float] = {}
    for match in re.finditer(r"--([\w-]+)\s*:\s*([\d.]+)(px|rem)", css):
        value = float(match.group(2)) * (16 if match.group(3) == "rem" else 1)
        name_to_px[match.group(1)] = round(value, 1)
    # fluid tokens declared as clamp(...) — keep their min and max stops as sizes
    for match in re.finditer(r"--([\w-]+)\s*:\s*clamp\(([^;}]*)", css):
        token_name = match.group(1)
        stops = [float(v) * (16 if unit == "rem" else 1)
                 for v, unit in re.findall(r"([\d.]+)(px|rem)", match.group(2))[:2]]
        if stops:
            name_to_px.setdefault(token_name, round(min(stops), 1))
            name_to_px.setdefault(token_name + "\u0001max", round(max(stops), 1))

    declared_px: set[float] = set()

    def resolve_value(raw_value: str) -> None:
        for px in re.findall(r"([\d.]+)px", raw_value):
            declared_px.add(round(float(px), 1))
        for rem in re.findall(r"([\d.]+)rem", raw_value):
            declared_px.add(round(float(rem) * 16, 1))
        for name in re.findall(r"var\(--([\w-]+)\)", raw_value):
            if name in name_to_px:
                declared_px.add(name_to_px[name])
            peak = name_to_px.get(name + "\u0001max")
            if peak is not None:
                declared_px.add(peak)
        # inside clamp(): bare rem/px terms handled above; also resolve a leading number with unit implied
        for clamp_body in re.findall(r"clamp\(([^)]*)\)", raw_value):
            for term in re.findall(r"([\d.]+)(px|rem)", clamp_body):
                value = float(term[0]) * (16 if term[1] == "rem" else 1)
                declared_px.add(round(value, 1))

    for match in re.finditer(r"font-size\s*:\s*([^;}{]+)", css, re.I):
        resolve_value(match.group(1))

    distinct = sorted(size for size in declared_px if size >= 12)
    count = len(distinct)
    if 5 <= count <= 9:
        ratio = 1.0
    elif count in (4, 10):
        ratio = 0.75
    elif count in (11, 12):
        ratio = 0.55  # dense docs / calibrated pages: acceptable but flag
    elif count == 3:
        ratio = 0.4
    else:
        ratio = 0.1
    record("type_scale", ratio, f"{count} distinct sizes ({', '.join(str(int(x)) if x == int(x) else str(x) for x in distinct[:10])})")

    # 4. spacing scale (px literals + space tokens referenced through var())
    space_tokens = {}
    for match in re.finditer(r"--space-([\w-]+)\s*:\s*([\d.]+)(px|rem)", css):
        value = float(match.group(2)) * (16 if match.group(3) == "rem" else 1)
        space_tokens[match.group(1)] = round(value)
    spacing_lookup = dict(name_to_px)
    for key, value in space_tokens.items():
        spacing_lookup["space-" + key] = value
    spacing = set()
    for match in re.finditer(r"(?:margin|padding|gap|row-gap|column-gap)(?:-[a-z]+)?\s*:\s*([^;}]+)", css, re.I):
        chunk = match.group(1)
        for value in re.findall(r"(\d+(?:\.\d+)?)px", chunk):
            spacing.add(round(float(value)))
        for token_name in re.findall(r"var\(--([\w-]+)\)", chunk):
            if token_name in spacing_lookup:
                spacing.add(spacing_lookup[token_name])
    count = len(spacing)
    if 6 <= count <= 11:
        ratio = 1.0
    elif 5 <= count <= 13:
        ratio = 0.7
    elif 4 <= count <= 16:
        ratio = 0.45
    else:
        ratio = 0.15
    record("spacing_scale", ratio, f"{count} distinct spacing values")

    # 5. interactive states
    checks = 0
    total = 4
    if re.search(r":hover", css):
        checks += 1
    if re.search(r":active|:checked|:pressed", css):
        checks += 1
    if re.search(r":disabled|\[disabled\]|aria-disabled", css):
        checks += 1
    if re.search(r":focus(-visible)?", css):
        checks += 1
    record("interactive_states", checks / total, f"{checks}/{total} state families styled")

    # 6. focus-visible
    focus_visible = 0.0
    if re.search(r":focus-visible", css):
        focus_visible = 1.0
    elif re.search(r":focus", css):
        focus_visible = 0.6
    if focus_visible and re.search(r"outline-offset", css):
        focus_visible = min(1.0, focus_visible + 0.1)
    record("focus_visible", focus_visible, "focus-visible + offset" if focus_visible >= 1 else
           ("focus styled" if focus_visible else "no focus styling"))

    # 7. reduced motion
    reduced = 0.0
    if re.search(r"prefers-reduced-motion", css, re.I):
        reduced = 1.0 if re.search(r"prefers-reduced-motion\s*:\s*reduce[\s\S]{0,400}(animation|transition)", css, re.I) else 0.6
    record("reduced_motion", reduced, "prefers-reduced-motion handled" if reduced else "unhandled")

    # 8. semantics
    landmarks = sum(1 for tag in ("header", "nav", "main", "footer") if re.search(rf"<{tag}\b", html, re.I))
    semantic_controls = all(re.search(rf"<{tag}\b", html, re.I) for tag in ("button",)) or "<a " in html.lower()
    ratio = (landmarks / 4) * 0.75 + (0.25 if semantic_controls else 0)
    if re.search(r"\bskip\b", html, re.I) and re.search(r"href=\"#main|href=\"#content", html, re.I):
        ratio = min(1.0, ratio + 0.1)
    record("semantics_landmarks", ratio, f"{landmarks}/4 landmarks")

    # 9. headings
    levels = [int(x) for x in re.findall(r"<h([1-6])\b", html, re.I)]
    h1 = levels.count(1)
    sequential = all(b <= a + 1 for a, b in zip(levels, levels[1:])) if levels else False
    ratio = 0.0
    if h1 == 1:
        ratio = 1.0 if sequential else 0.6
    elif h1 > 1:
        ratio = 0.2
    record("heading_integrity", ratio, f"h1 count {h1}, sequential {sequential}")

    # 10. input labels
    inputs = [m for m in re.finditer(r"<input\b[^>]*>", html, re.I)
              if (re.search(r'type="(text|email|password|search|tel|url|number|date)"', m.group(0), re.I)
                  or "type=" not in m.group(0))]
    labels = len(re.findall(r"<label\b", html, re.I))
    aria = len(re.findall(r'aria-label="', html, re.I))
    if not inputs:
        ratio = 1.0
        reason = "no form inputs"
    else:
        covered = min(len(inputs), labels + aria)
        ratio = covered / len(inputs)
        reason = f"{covered}/{len(inputs)} inputs labelled"
    record("input_labels", ratio, reason)

    # 11. responsive
    ratio = 0.0
    media = len(re.findall(r"@media", css, re.I))
    if media >= 2:
        ratio += 0.45
    elif media == 1:
        ratio += 0.3
    if "width=device-width" in html.lower():
        ratio += 0.2
    if re.search(r"@supports|100svh|100dvh|clamp\(", css):
        ratio += 0.15
    if re.search(r"grid-template-columns[\s\S]{0,80}auto-fit|flex-wrap|grid-template-areas", css, re.I):
        ratio += 0.2
    record("responsive", ratio, f"{media} media queries, fluid units")

    # 12. self-contained
    external_scripts = re.findall(r"<script[^>]+src=\"https?://[^\"]+\"", html, re.I)
    external_css = re.findall(r"<link[^>]+rel=\"stylesheet\"[^>]+href=\"https?://[^\"]+\"", html, re.I)
    google_fonts = len(re.findall(r"fonts\.googleapis", html, re.I))
    ratio = 1.0 - min(0.6, 0.2 * len(external_scripts)) - min(0.3, 0.1 * max(0, len(external_css) - google_fonts))
    record("self_contained", max(0.0, ratio),
           f"{len(external_scripts)} external scripts, {len(external_css)} external stylesheets")

    # 13. head meta
    checks = sum(1 for pattern in (r"<title>[^<]+</title>", r'name="description"',
                                   r'name="viewport"', r'rel="icon"|rel="shortcut icon"',
                                   r'og:title', r"<html[^>]+lang=")
                 if re.search(pattern, html, re.I))
    record("head_meta", checks / 6, f"{checks}/6 head essentials")

    # 14. custom easing
    beziers = len(set(re.findall(r"cubic-bezier\([^)]+\)", css, re.I)))
    record("custom_easing", min(1.0, beziers / 2), f"{beziers} custom cubic-bezier curves")

    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="QILO craft_check — static craft index")
    parser.add_argument("files", nargs="+")
    parser.add_argument("--min-score", type=int, default=80)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    paths = [Path(p) for p in args.files]
    missing = [str(p) for p in paths if not p.exists()]
    if missing:
        print(f"error: file not found: {', '.join(missing)}", file=sys.stderr)
        return 2
    html, css, raw = _read(paths)
    results = evaluate(html, css, raw)
    total = round(sum(item["points"] for item in results.values()), 1)

    if args.json:
        print(json.dumps({"files": [str(p) for p in paths], "score": total, "max": MAX,
                          "checks": results}, indent=2))
    else:
        print("QILO craft_check")
        print("target:", ", ".join(str(p) for p in paths))
        print()
        for key, item in results.items():
            filled = "█" * round(item["ratio"] * 10) + "░" * (10 - round(item["ratio"] * 10))
            print(f"  {filled}  {item['points']:>5}/{item['max']:<3} {key:<22} {item['reason']}")
        print()
        print(f"static craft index: {total}/{MAX}")
        verdict = ("premium-ready (verify visually)" if total >= 92 else
                   "ship (verify visually)" if total >= 85 else
                   "fix before shipping" if total >= args.min_score else "below threshold")
        print(f"verdict: {verdict} · threshold {args.min_score}")
        if total < args.min_score:
            weakest = sorted(results.items(), key=lambda kv: kv[1]["ratio"])[:3]
            print("weakest:", ", ".join(f"{k} ({v['ratio']:.0%})" for k, v in weakest))

    failed = total < args.min_score
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

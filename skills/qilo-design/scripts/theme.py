#!/usr/bin/env python3
"""QILO theme engine — deterministic OKLCH palettes, contrast-proof tokens, scales.

Standard library only. Commands:

  build   Derive a full token palette from a world preset or explicit colors,
          auto-correcting every critical pair to WCAG AA/AAA.
  check   Parse CSS custom properties from a file and audit contrast pairs.
  scales  Emit a modular type scale and a spacing scale as CSS or JSON.

Examples:
  python3 theme.py build --world quiet-bone --mode light
  python3 theme.py build --ground "#F5F1E8" --ink "#17150F" --accent "#6E1E23" --mode dark
  python3 theme.py check --file site.html
  python3 theme.py scales --ratio 1.333 --format css
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------- color math

def _srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _linear_to_srgb(c: float) -> float:
    return c * 12.92 if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055


def _clamp01(x: float) -> float:
    return 0.0 if x < 0 else 1.0 if x > 1 else x


def hex_to_rgb(value: str) -> tuple[float, float, float]:
    v = value.strip().lstrip("#")
    if len(v) == 3:
        v = "".join(ch * 2 for ch in v)
    if len(v) != 6 or not re.fullmatch(r"[0-9a-fA-F]{6}", v):
        raise ValueError(f"invalid hex color: {value!r}")
    return tuple(int(v[i:i + 2], 16) / 255.0 for i in (0, 2, 4))  # type: ignore[return-value]


def rgb_to_hex(rgb: tuple[float, float, float]) -> str:
    return "#" + "".join(f"{round(_clamp01(c) * 255):02X}" for c in rgb)


class _M3:
    """Tiny 3x3 matrix helper (row-major)."""

    def __init__(self, rows):
        self.rows = rows

    def __call__(self, v):
        a, b, c = self.rows
        x, y, z = v
        return (
            a[0] * x + a[1] * y + a[2] * z,
            b[0] * x + b[1] * y + b[2] * z,
            c[0] * x + c[1] * y + c[2] * z,
        )


_LINEAR_RGB_TO_LMS = _M3([
    [0.4122214708, 0.5363325363, 0.0514459929],
    [0.2119034982, 0.6806995451, 0.1073969566],
    [0.0883024619, 0.2817188376, 0.6299787005],
])
_LMS_TO_LINEAR_RGB = _M3([
    [4.0767416621, -3.3077115913, 0.2309699292],
    [-1.2684380046, 2.6097574011, -0.3413193965],
    [-0.0041960863, -0.7034186147, 1.7076147010],
])
_LMS_TO_LAB = _M3([
    [0.2104542553, 0.7936177850, -0.0040720468],
    [1.9779984951, -2.4285922050, 0.4505937099],
    [0.0259040371, 0.7827717662, -0.8086757660],
])
_LAB_TO_LMS = _M3([
    [1.0, 0.3963377774, 0.2158037573],
    [1.0, -0.1055613458, -0.0638541728],
    [1.0, -0.0894841775, -1.2914855480],
])


def _cbrt(x: float) -> float:
    return math.copysign(abs(x) ** (1 / 3), x)


def rgb_to_oklab(rgb: tuple[float, float, float]) -> tuple[float, float, float]:
    linear = tuple(_srgb_to_linear(c) for c in rgb)
    lms = _LINEAR_RGB_TO_LMS(linear)
    lab = _LMS_TO_LAB(tuple(_cbrt(c) for c in lms))
    return lab  # type: ignore[return-value]


def oklab_to_rgb(lab: tuple[float, float, float]) -> tuple[float, float, float]:
    lms = _LAB_TO_LMS(lab)
    linear = _LMS_TO_LINEAR_RGB(tuple(c ** 3 for c in lms))
    return tuple(_linear_to_srgb(c) for c in linear)  # type: ignore[return-value]


def rgb_to_oklch(rgb: tuple[float, float, float]) -> tuple[float, float, float]:
    L, a, b = rgb_to_oklab(rgb)
    C = math.hypot(a, b)
    h = math.degrees(math.atan2(b, a)) % 360.0
    return L, C, h


def _in_gamut(rgb: tuple[float, float, float], eps: float = 1e-4) -> bool:
    return all(-eps <= c <= 1 + eps for c in rgb)


def oklch_to_rgb(lch: tuple[float, float, float]) -> tuple[float, float, float]:
    """Convert OKLCH to sRGB, reducing chroma until the color is in gamut."""
    L, C, h = lch[0], max(0.0, lch[1]), lch[2]
    rgb = oklab_to_rgb(_polar_to_cart(L, C, h))
    if _in_gamut(rgb):
        return (_clamp01(rgb[0]), _clamp01(rgb[1]), _clamp01(rgb[2]))
    lo, hi = 0.0, C
    for _ in range(40):
        mid = (lo + hi) / 2
        candidate = oklab_to_rgb(_polar_to_cart(L, mid, h))
        if _in_gamut(candidate):
            lo = mid
        else:
            hi = mid
    rgb = oklab_to_rgb(_polar_to_cart(L, lo, h))
    return (_clamp01(rgb[0]), _clamp01(rgb[1]), _clamp01(rgb[2]))


def _polar_to_cart(L: float, C: float, h: float) -> tuple[float, float, float]:
    rad = math.radians(h)
    return L, C * math.cos(rad), C * math.sin(rad)


def oklch_hex(L: float, C: float, h: float) -> str:
    return rgb_to_hex(oklch_to_rgb((_clamp01(L), max(0.0, C), h % 360)))


def oklch_css(L: float, C: float, h: float) -> str:
    return f"oklch({L:.3f} {max(0.0, C):.3f} {h % 360:.1f})"


def relative_luminance(rgb: tuple[float, float, float]) -> float:
    r, g, b = (_srgb_to_linear(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(a: str | tuple[float, float, float], b: str | tuple[float, float, float]) -> float:
    ra = hex_to_rgb(a) if isinstance(a, str) else a
    rb = hex_to_rgb(b) if isinstance(b, str) else b
    la, lb = relative_luminance(ra), relative_luminance(rb)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# ---------------------------------------------------------------- helpers

def _lc(hex_value: str) -> tuple[float, float, float]:
    return rgb_to_oklch(hex_to_rgb(hex_value))


def _best_text_on(bg_hex: str) -> str:
    """Return near-white or near-black, whichever has more contrast."""
    light = "#FAF8F3"
    dark = "#12100E"
    return light if contrast_ratio(light, bg_hex) >= contrast_ratio(dark, bg_hex) else dark


def ensure_contrast(fg: str, bg: str, minimum: float, lighten: bool | None = None) -> str:
    """Move fg along OKLCH lightness until it reaches the minimum ratio against bg."""
    if contrast_ratio(fg, bg) >= minimum:
        return fg
    L, C, h = _lc(fg)
    bg_lum = relative_luminance(hex_to_rgb(bg))
    # Decide direction: away from the background's lightness.
    if lighten is None:
        lighten = bg_lum < 0.18  # dark background -> lighten the fg
    # Try the preferred direction first, then the opposite (a "light" mode on a
    # dark ground needs to lighten text, and vice versa).
    for direction in ((1 if lighten else -1), (-1 if lighten else 1)):
        candidate_L = L
        for _ in range(120):
            candidate_L += 0.012 * direction
            if candidate_L > 1.0 or candidate_L < 0.0:
                break
            candidate = oklch_hex(candidate_L, C, h)
            if contrast_ratio(candidate, bg) >= minimum:
                return candidate
    # Max-contrast fallback: whichever pole wins against this background.
    return "#FFFFFF" if contrast_ratio("#FFFFFF", bg) >= contrast_ratio("#000000", bg) else "#000000"


def mix_oklch(a: str, b: str, t: float) -> str:
    La, Ca, ha = _lc(a)
    Lb, Cb, hb = _lc(b)
    # shortest hue path
    dh = ((hb - ha + 540) % 360) - 180
    return oklch_hex(La + (Lb - La) * t, Ca + (Cb - Ca) * t, (ha + dh * t) % 360)


# ---------------------------------------------------------------- worlds

WORLDS: dict[str, dict[str, str]] = {
    "quiet-bone":        {"ground": "#F4F1EA", "ink": "#17150F", "accent": "#8A5A2B"},
    "deep-ink":          {"ground": "#0E1414", "ink": "#F2EFE9", "accent": "#C6F24E"},
    "duotone-editorial": {"ground": "#F6F2EA", "ink": "#1B1B1B", "accent": "#B3251E"},
    "acid-pop":          {"ground": "#F2F2EE", "ink": "#111111", "accent": "#D6FF3F"},
    "earth-pigment":     {"ground": "#EFE7DA", "ink": "#22201C", "accent": "#9C3D2E"},
    "nordic-light":      {"ground": "#F5F7F6", "ink": "#16201F", "accent": "#2F6F6A"},
    "cobalt-chalk":      {"ground": "#F7F7F5", "ink": "#131313", "accent": "#1E3EC8"},
    "terracotta-sun":    {"ground": "#F3EDE4", "ink": "#21201B", "accent": "#C2622E"},
    "midnight-instrument": {"ground": "#0F1216", "ink": "#E8E6E1", "accent": "#6FB4FF"},
    "oxblood-bone":      {"ground": "#F1ECE3", "ink": "#1A1512", "accent": "#6E1E23"},
    "forest-archive":    {"ground": "#EEEDE6", "ink": "#1A241C", "accent": "#3E5C3A"},
}


def build_palette(ground: str, ink: str, accent: str, mode: str = "light") -> dict:
    g_L, g_C, g_h = _lc(ground)
    i_L, i_C, i_h = _lc(ink)
    a_L, a_C, a_h = _lc(accent)
    light = mode == "light"

    if light:
        bg = ground
        surface = oklch_hex(min(0.995, g_L + 0.022), g_C * 0.7, g_h)
        sunken = oklch_hex(max(0.0, g_L - 0.035), g_C * 0.9, g_h)
        border = mix_oklch(ground, ink, 0.16)
        ink_final = ink
        muted = ensure_contrast(oklch_hex(min(0.99, i_L + 0.24), i_C * 0.55, i_h), bg, 4.5, lighten=False)
        faint = ensure_contrast(oklch_hex(min(0.99, i_L + 0.32), i_C * 0.45, i_h), bg, 3.0, lighten=False)
        accent_bg = accent
        accent_hover = oklch_hex(max(0.0, a_L - 0.06), a_C * 1.04, a_h)
    else:
        # Re-derive a dark ladder from the brand hues — never invert.
        bg = ground if g_L < 0.3 else oklch_hex(0.155, min(0.03, g_C + 0.008), g_h)
        surface = oklch_hex(0.205, min(0.035, g_C + 0.012), g_h)
        sunken = oklch_hex(0.125, min(0.02, g_C + 0.004), g_h)
        border = mix_oklch(bg, "#FFFFFF", 0.16)
        ink_final = ensure_contrast(oklch_hex(0.95, min(0.02, i_C), i_h), bg, 12.0, lighten=True)
        muted = ensure_contrast(oklch_hex(0.74, min(0.04, i_C + 0.01), i_h), bg, 4.5, lighten=True)
        faint = ensure_contrast(oklch_hex(0.62, min(0.03, i_C + 0.01), i_h), bg, 3.0, lighten=True)
        accent_bg = ensure_contrast(oklch_hex(max(a_L, 0.68), a_C, a_h), bg, 3.0, lighten=True)
        accent_hover = oklch_hex(min(1.0, _lc(accent_bg)[0] + 0.05), a_C, a_h)

    accent_ink = _best_text_on(accent_bg)
    # Accent used as *text/icon* must clear 3:1 against both bg and surface.
    accent_text = accent_bg
    for backdrop in (bg, surface):
        accent_text = ensure_contrast(accent_text, backdrop, 3.0, lighten=(not light))
    # Focus must read against bg, surface and accent.
    focus = accent_bg
    for bg_candidate in (bg, surface):
        focus = ensure_contrast(focus, bg_candidate, 3.0, lighten=(not light))
    semantic = {}
    for name, hue in (("success", 150.0), ("warn", 85.0), ("danger", 27.0)):
        L = 0.52 if light else 0.74
        C = 0.13 if light else 0.12
        semantic[name] = ensure_contrast(oklch_hex(L, C, hue), bg, 4.5 if name != "warn" else 3.5, lighten=(not light))

    tokens: dict[str, str] = {
        "bg": bg,
        "surface": surface,
        "sunken": sunken,
        "border": border,
        "ink": ink_final,
        "muted": muted,
        "faint": faint,
        "accent": accent_bg,
        "accent-text": accent_text,
        "accent-hover": accent_hover,
        "accent-ink": accent_ink,
        "focus": focus,
        **{f"semantic-{k}": v for k, v in semantic.items()},
    }

    pairs = [
        ("body text", "ink", "bg", 4.5),
        ("text on surface", "ink", "surface", 4.5),
        ("muted text", "muted", "bg", 4.5),
        ("faint meta", "faint", "bg", 3.0),
        ("accent label", "accent-text", "bg", 3.0),
        ("accent text on surface", "accent-text", "surface", 3.0),
        ("text on accent", "accent-ink", "accent", 4.5),
        ("focus vs bg", "focus", "bg", 3.0),
        ("focus vs surface", "focus", "surface", 3.0),
        ("danger text", "semantic-danger", "bg", 4.5),
    ]
    report = []
    for label, fg_key, bg_key, minimum in pairs:
        ratio = contrast_ratio(tokens[fg_key], tokens[bg_key])
        report.append({"pair": label, "fg": tokens[fg_key], "bg": tokens[bg_key],
                       "ratio": round(ratio, 2), "min": minimum, "pass": ratio + 1e-9 >= minimum})
    return {"tokens": tokens, "pairs": report, "mode": mode, "worlds_ground": ground}


def _tokens_to_css(palette: dict) -> str:
    lines = [":root {"]
    for key, value in palette["tokens"].items():
        L, C, h = _lc(value)
        lines.append(f"  --{key}: {value}; /* {oklch_css(L, C, h)} */")
    lines.append("}")
    return "\n".join(lines)


# ---------------------------------------------------------------- scales

RATIOS = {"1.2": 1.2, "1.25": 1.25, "1.333": 4 / 3, "1.414": math.sqrt(2), "1.5": 1.5}


def type_scale(base: float, ratio: float, steps_down: int = 2, steps_up: int = 6) -> list[dict]:
    out = []
    for i in range(-steps_down, steps_up + 1):
        px = base * (ratio ** i)
        out.append({"name": f"step-{i:+d}", "px": round(px, 1), "rem": round(px / 16, 3)})
    return out


def space_scale(base: int = 8) -> list[dict]:
    if base not in (4, 8):
        raise ValueError("space base must be 4 or 8")
    mults = [1, 2, 3, 4, 6, 8, 12, 16, 24] if base == 4 else [1, 2, 3, 4, 5, 6, 8, 12, 16]
    return [{"name": f"space-{base * m}", "px": base * m} for m in mults]


# ---------------------------------------------------------------- check

TOKEN_ALIASES = {
    "bg": {"bg", "background", "color-bg", "ground", "background-color"},
    "surface": {"surface", "card", "color-surface", "panel"},
    "ink": {"ink", "text", "color-text", "foreground", "fg"},
    "muted": {"muted", "ink-muted", "text-muted", "color-muted", "secondary-text"},
    "accent": {"accent", "primary", "brand", "color-accent"},
    "accent-ink": {"accent-ink", "on-accent", "accent-text", "on-primary", "primary-ink"},
    "focus": {"focus", "ring", "focus-ring"},
    "border": {"border", "line", "rule"},
}


def extract_tokens(text: str) -> dict[str, str]:
    found: dict[str, str] = {}
    for match in re.finditer(r"--([a-zA-Z0-9_-]+)\s*:\s*(#[0-9a-fA-F]{3,8})", text):
        found.setdefault(match.group(1).lower(), match.group(2))
    resolved: dict[str, str] = {}
    for role, aliases in TOKEN_ALIASES.items():
        for alias in aliases:
            if alias in found:
                resolved[role] = found[alias]
                break
    return resolved


def check_file(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    tokens = extract_tokens(text)
    pairs = []
    checks = [
        ("body text", "ink", "bg", 4.5),
        ("text on surface", "ink", "surface", 4.5),
        ("muted text", "muted", "bg", 4.5),
        ("accent text", "accent", "bg", 3.0),
        ("text on accent", "accent-ink", "accent", 4.5),
        ("focus vs bg", "focus", "bg", 3.0),
        ("focus vs surface", "focus", "surface", 3.0),
    ]
    for label, fg, bg_role, minimum in checks:
        if fg in tokens and bg_role in tokens:
            ratio = contrast_ratio(tokens[fg], tokens[bg_role])
            pairs.append({"pair": label, "fg": tokens[fg], "bg": tokens[bg_role],
                          "ratio": round(ratio, 2), "min": minimum, "pass": ratio + 1e-9 >= minimum})
    missing = [role for role, aliases in TOKEN_ALIASES.items()
               if role in ("bg", "ink", "accent", "accent-ink") and role not in tokens]
    return {"file": str(path), "tokens": tokens, "pairs": pairs, "missing_roles": missing}


# ---------------------------------------------------------------- cli

def _print_palette(palette: dict, fmt: str) -> None:
    if fmt == "json":
        print(json.dumps(palette, indent=2))
        return
    print(_tokens_to_css(palette))
    print()
    print("/* WCAG audit */")
    for row in palette["pairs"]:
        flag = "PASS" if row["pass"] else "FAIL"
        print(f"/* {flag} · {row['pair']}: {row['ratio']}:1 (min {row['min']}) */")


def cmd_build(args: argparse.Namespace) -> int:
    world = WORLDS.get(args.world or "")
    ground = args.ground or (world or {}).get("ground")
    ink = args.ink or (world or {}).get("ink")
    accent = args.accent or (world or {}).get("accent")
    if not (ground and ink and accent):
        print("error: provide --world or all of --ground --ink --accent", file=sys.stderr)
        return 2
    for label, value in (("ground", ground), ("ink", ink), ("accent", accent)):
        try:
            hex_to_rgb(value)
        except ValueError as exc:
            print(f"error: {label}: {exc}", file=sys.stderr)
            return 2
    palette = build_palette(ground, ink, accent, mode=args.mode)
    _print_palette(palette, args.format)
    failed = [row for row in palette["pairs"] if not row["pass"]]
    return 1 if failed else 0


def cmd_check(args: argparse.Namespace) -> int:
    paths = [Path(p) for p in args.file]
    results = [check_file(p) for p in paths]
    failed = False
    for result in results:
        if args.json:
            print(json.dumps(result, indent=2))
            continue
        print(f"\n{result['file']}")
        if not result["tokens"]:
            print("  no CSS custom-property tokens found (expected --bg/--ink/--accent…)")
            continue
        if result["pairs"]:
            for row in result["pairs"]:
                flag = "PASS" if row["pass"] else "FAIL"
                print(f"  {flag}  {row['pair']:<18} {row['ratio']:>5}:1  min {row['min']}  {row['fg']} on {row['bg']}")
                failed = failed or not row["pass"]
        else:
            print("  tokens found but no comparable pairs (need bg+ink at minimum)")
        if result["missing_roles"]:
            print(f"  note: missing roles -> {', '.join(result['missing_roles'])}")
    return 1 if failed else 0


def cmd_scales(args: argparse.Namespace) -> int:
    ratio = RATIOS.get(str(args.ratio))
    if ratio is None:
        try:
            ratio = float(args.ratio)
        except ValueError:
            print(f"error: invalid ratio {args.ratio!r}", file=sys.stderr)
            return 2
    types = type_scale(float(args.base), ratio)
    spaces = space_scale(int(args.space))
    if args.format == "json":
        print(json.dumps({"type": types, "space": spaces, "ratio": ratio}, indent=2))
        return 0
    print(":root {")
    for step in types:
        print(f"  --text-{step['name'].replace('step-', '').replace('+', '')}: {step['rem']}rem; /* {step['px']}px */")
    for step in spaces:
        print(f"  --{step['name']}: {step['px']}px;")
    print("}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="QILO theme engine")
    sub = parser.add_subparsers(dest="command", required=True)

    p_build = sub.add_parser("build", help="derive a contrast-proof palette")
    p_build.add_argument("--world", choices=sorted(WORLDS))
    p_build.add_argument("--ground")
    p_build.add_argument("--ink")
    p_build.add_argument("--accent")
    p_build.add_argument("--mode", choices=("light", "dark"), default="light")
    p_build.add_argument("--format", choices=("css", "json"), default="css")
    p_build.set_defaults(func=cmd_build)

    p_check = sub.add_parser("check", help="audit contrast pairs in files")
    p_check.add_argument("--file", nargs="+", required=True)
    p_check.add_argument("--json", action="store_true")
    p_check.set_defaults(func=cmd_check)

    p_scales = sub.add_parser("scales", help="emit type/space scales")
    p_scales.add_argument("--ratio", default="1.333")
    p_scales.add_argument("--base", default="16")
    p_scales.add_argument("--space", default="8", choices=("4", "8"))
    p_scales.add_argument("--format", choices=("css", "json"), default="css")
    p_scales.set_defaults(func=cmd_scales)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

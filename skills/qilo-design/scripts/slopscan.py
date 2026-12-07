#!/usr/bin/env python3
"""QILO slopscan — static detector for generic, junior, or AI-default design.

Checks HTML/CSS for the defect catalog (references/defect-catalog.md) without a
browser. Exit code 1 when critical defects are present (or, with --strict, any
high-severity defect).

Usage:
  python3 slopscan.py site.html
  python3 slopscan.py site.html styles.css --strict
  python3 slopscan.py site.html --json > report.json

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path

SEVERITIES = {"C": "critical", "H": "high", "M": "medium", "L": "low"}
WEIGHTS = {"C": 15, "H": 6, "M": 2, "L": 1}


@dataclass
class Finding:
    code: str
    severity: str
    title: str
    detail: str
    hint: str
    line: int | None = None

    def as_dict(self) -> dict:
        data = {
            "code": self.code,
            "severity": self.severity,
            "level": SEVERITIES[self.severity],
            "title": self.title,
            "detail": self.detail,
            "hint": self.hint,
        }
        if self.line is not None:
            data["line"] = self.line
        return data


@dataclass
class Document:
    """Everything the rules need, extracted once."""

    paths: list[Path]
    raw: str
    html: str
    css: str
    lang: str | None = None
    has_doctype: bool = False
    tags: list[tuple[str, dict[str, str]]] = field(default_factory=list)
    text: str = ""
    heading_levels: list[int] = field(default_factory=list)
    imgs: list[dict[str, str]] = field(default_factory=list)
    buttons: list[dict[str, str]] = field(default_factory=list)
    anchors: list[dict[str, str]] = field(default_factory=list)
    inputs: list[dict[str, str]] = field(default_factory=list)
    labels: int = 0
    meta: dict[str, str] = field(default_factory=dict)
    title: str | None = None
    inline_handlers: int = 0
    clickable_noninteractive: list[str] = field(default_factory=list)
    emojis: list[tuple[str, str]] = field(default_factory=list)  # (emoji, context)
    iconfont: bool = False
    forbidden: list[tuple[str, str]] = field(default_factory=list)
    offender_notes: int = 0
    error_notes: int = 0


class _Extractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.doc = Document(paths=[], raw="", html="", css="")
        self._in_style = False
        self._in_text = False
        self._in_title = False
        self._context: list[str] = []
        self._stack: list[tuple[str, dict[str, str]]] = []
        self._text_parts: list[str] = []
        self._style_parts: list[str] = []

    # -- helpers
    def _ctx_class(self) -> str:
        classes = " ".join(attrs.get("class", "") for _, attrs in self._stack).lower()
        return classes

    def handle_starttag(self, tag: str, attrs_list: list[tuple[str, str | None]]) -> None:
        attrs = {k: (v if v is not None else "") for k, v in attrs_list}
        doc = self.doc
        doc.tags.append((tag, attrs))
        if tag == "style":
            self._in_style = True
        if tag in ("p", "li", "div", "section", "span", "a", "button", "h1", "h2", "h3", "h4", "h5", "h6", "td", "th", "label", "figcaption", "blockquote", "summary", "option"):
            self._in_text = True
        if tag == "html":
            doc.lang = attrs.get("lang") or doc.lang
        if tag == "img":
            doc.imgs.append(attrs)
        elif tag == "button":
            doc.buttons.append(attrs)
        elif tag == "a":
            doc.anchors.append(attrs)
        elif tag == "input":
            doc.inputs.append(attrs)
        elif tag == "label":
            doc.labels += 1
        elif tag == "title":
            self._in_text = True
            self._text_parts = []
            self._in_title = True
        elif tag == "meta":
            name = (attrs.get("name") or attrs.get("property") or "").lower()
            if name:
                doc.meta[name] = attrs.get("content", "")
            if "viewport" in name:
                doc.meta["viewport"] = attrs.get("content", "")
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            doc.heading_levels.append(int(tag[1]))
        if re.match(r"^h[1-6]$", tag):
            self._in_text = True
        if tag in ("link",) and "font-awesome" in attrs.get("href", "").lower():
            doc.iconfont = True
        for key in attrs:
            if key.startswith("on"):
                doc.inline_handlers += 1
        if tag in ("div", "span") and any(k.startswith("on") for k in attrs):
            classes = attrs.get("class", "")
            doc.clickable_noninteractive.append(f"<{tag} class=\"{classes}\">")
        self._stack.append((tag, attrs))

    def handle_startendtag(self, tag: str, attrs_list: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs_list)
        self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag == "style":
            self._in_style = False
        if tag == "title":
            if self._in_title and not self.doc.title:
                self.doc.title = "".join(self._text_parts).strip()
            self._in_title = False
            self._in_text = False
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6", "title"):
            self._text_parts = []
        if self._stack:
            # pop until matching tag (defensive against stray end tags)
            for index in range(len(self._stack) - 1, -1, -1):
                if self._stack[index][0] == tag:
                    del self._stack[index:]
                    break

    def handle_data(self, data: str) -> None:
        if self._in_style:
            self._style_parts.append(data)
        elif self._in_text:
            self._text_parts.append(data)
            self.doc.text += " " + data
            emoji = re.findall(
                r"[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D\u20E3]",
                data,
            )
            if emoji:
                context = self._ctx_class() + " " + "".join(t for t, _ in self._stack[-3:])
                for char in emoji:
                    if char not in ("\uFE0F", "\u200D"):
                        self.doc.emojis.append((char, context.lower()))

    def handle_comment(self, data: str) -> None:
        lowered = data.lower()
        if "todo" in lowered or "fixme" in lowered:
            self.doc.forbidden.append(("structural", data.strip()))


# ---------------------------------------------------------------- extraction

def extract_document(paths: list[Path]) -> Document:
    html_parts: list[str] = []
    css_parts: list[str] = []
    for path in paths:
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix.lower() == ".css":
            css_parts.append(text)
        else:
            html_parts.append(text)
    html = "\n".join(html_parts)
    extractor = _Extractor()
    extractor.feed(html)
    doc = extractor.doc
    doc.paths = paths
    doc.html = html
    doc.raw = html + "\n" + "\n".join(css_parts)
    doc.css = "\n".join(extractor._style_parts + css_parts)
    doc.has_doctype = bool(re.search(r"<!doctype\s+html", html, re.I))
    return doc


# ---------------------------------------------------------------- color utils

HEX_RE = re.compile(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b")


def hex_to_rgb(value: str) -> tuple[float, float, float]:
    v = value.lstrip("#")
    if len(v) == 3:
        v = "".join(ch * 2 for ch in v)
    return tuple(int(v[i:i + 2], 16) / 255.0 for i in (0, 2, 4))  # type: ignore[return-value]


def _linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(value: str) -> float:
    r, g, b = (_linear(c) for c in hex_to_rgb(value))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def hue_sat(value: str) -> tuple[float, float]:
    r, g, b = hex_to_rgb(value)
    mx, mn = max(r, g, b), min(r, g, b)
    delta = mx - mn
    if delta < 1e-6:
        return 0.0, 0.0
    if mx == r:
        hue = 60 * (((g - b) / delta) % 6)
    elif mx == g:
        hue = 60 * ((b - r) / delta + 2)
    else:
        hue = 60 * ((r - g) / delta + 4)
    sat = 0.0 if mx == 0 else delta / mx
    return hue, sat


def is_purple_indigo(value: str) -> bool:
    hue, sat = hue_sat(value)
    return 235 <= hue <= 295 and sat >= 0.35


# ---------------------------------------------------------------- rule set

PLACEHOLDER_PATTERNS = [
    r"lorem ipsum", r"dolor sit amet", r"consectetur", r"your headline here",
    r"título de exemplo", r"titulo de exemplo", r"texto de exemplo", r"seu título aqui",
    r"your title here", r"placeholder text", r"insert headline", r"company name here",
    r"nome da empresa aqui", r"\[your", r"\[seu", r"xxx+", r"tbd\b",
]
GENERIC_ALT = {"image", "imagem", "photo", "foto", "picture", "figura", "img", "icon", "ícone", "icone", "logo"}
PT_HINTS = {"não", "para", "com", "uma", "você", "serviço", "sobre", "entre", "mais",
            "nossos", "nossa", "aqui", "também", "como", "pelo", "essa", "seu", "sua",
            "nós", "é", "são", "tem", "fazer", "todos", "das", "dos"}


def _css_block_count(css: str, pattern: str) -> int:
    return len(re.findall(pattern, css, re.I))


def _distinct(css: str, pattern: str) -> set[str]:
    values = set()
    for match in re.finditer(pattern, css, re.I):
        values.add(match.group(1).strip().lower())
    return values


def _line_of(raw: str, needle: str) -> int | None:
    index = raw.lower().find(needle.lower())
    return None if index < 0 else raw[:index].count("\n") + 1


def run_rules(doc: Document) -> list[Finding]:
    f: list[Finding] = []
    css = doc.css
    raw = doc.raw
    lower = raw.lower()
    text_lower = " ".join(doc.text.split()).lower()

    is_draft = any(part in ("assets", "tests") for path in doc.paths for part in path.parts)
    # Teaching files may declare: <!-- qilo-demo-intentional: CODE, CODE -->
    demo_codes = set()
    for match in re.finditer(r"qilo-demo-intentional:([^*\n]+)", raw, re.I):
        demo_codes.update(code.strip().upper() for code in re.split(r"[,\s]+", match.group(1).strip()) if code.strip())

    def add(code: str, sev: str, title: str, detail: str, hint: str, needle: str | None = None) -> None:
        if is_draft and sev in ("M", "L"):
            return  # drafts (template, fixtures) may carry intentional medium/low markers
        if code.upper() in demo_codes:
            return  # explicitly exempted teaching anti-pattern (calibration pages)
        f.append(Finding(code, sev, title, detail, hint, _line_of(raw, needle) if needle else None))

    # ---- concept / critical ----
    gradient_text = bool(re.search(r"background-clip\s*:\s*text|-webkit-background-clip\s*:\s*text", css, re.I))
    if gradient_text:
        add("A1a", "C", "Gradient-clipped text",
            "Text painted with a background gradient (background-clip: text).",
            "Use solid ink; let composition carry the confidence.", "background-clip: text")

    for gradient in re.findall(r"linear-gradient\(([^;{}]+)\)", css, re.I):
        purples = [h for h in HEX_RE.findall(gradient) if is_purple_indigo("#" + h)]
        if len(purples) >= 2:
            add("A1b", "C", "Purple/indigo gradient as the brand idea",
                f"Gradient built on category-reflex purples: {', '.join('#' + p for p in purples)}.",
                "Derive the palette from the brand world (theme.py); one accent ≤ 10% area.",
                "linear-gradient")
            break

    for pattern in PLACEHOLDER_PATTERNS:
        if re.search(pattern, text_lower) or re.search(pattern, lower):
            add("B8", "C", "Placeholder content",
                f"Placeholder pattern found: /{pattern}/.",
                "Real names, prices, headlines and microcopy — placeholder text is a critical defect.",
                re.search(pattern, lower).group(0) if re.search(pattern, lower) else None)
            break

    for anchor in doc.anchors:
        href = anchor.get("href", "").strip()
        if href in ("#", "") or href.lower().startswith("javascript:void"):
            add("G1", "C", "Dead link",
                f"Anchor with href=\"{href}\" — pretends to navigate.",
                "Point to a real target or render it as non-interactive content.", 'href="#"' if href == "#" else None)
            break

    if re.search(r"outline\s*:\s*(none|0)", css, re.I) and not re.search(r":focus(-visible)?", css, re.I):
        add("G2", "C", "Focus outline removed without replacement",
            "CSS disables the outline and defines no visible focus style.",
            "outline: 2px solid var(--focus); outline-offset: 2px.", "outline: none")

    if re.search(r"transition\s*:\s*all\b", css, re.I):
        add("F1", "C", "transition: all",
            "Animating every property with default easing is the signature of default output.",
            "Transition specific properties with a curated curve (160–320ms).", "transition: all")

    # ---- concept / high ----
    interactive = bool(doc.buttons or doc.anchors)
    if interactive and not re.search(r":hover", css):
        add("G3a", "H", "No hover states",
            "Interactive elements exist but no :hover style is defined.",
            "Every control needs default/hover/active/focus/disabled.")

    if interactive and not re.search(r":focus(-visible)?", css):
        add("G2b", "H", "No visible focus style",
            "No :focus or :focus-visible rule anywhere.",
            "Add a ≥ 3:1 focus ring with offset 2px.")

    if re.search(r"@keyframes|animation\s*:", css, re.I) or re.search(r"transition\s*:", css, re.I):
        if not re.search(r"prefers-reduced-motion", css, re.I):
            add("F3", "H", "prefers-reduced-motion not handled",
                "Motion exists but the reduced-motion preference is ignored.",
                "Provide a real reduced alternative (no transforms, ≤120ms fades).")

    if re.search(r"(width|height|top|left|margin|padding)\b[^;{}]*[;]?\s*[^;{}]*\btransition", css, re.I) or \
            re.search(r"transition[^;]*\b(width|height|top|left|margin|padding)\b", css, re.I):
        add("F2", "H", "Layout properties animated",
            "Transitions include layout properties (width/height/top/left/margin/padding).",
            "Animate transform and opacity only.", "transition")

    # three-up reflex
    equal_three = bool(re.search(r"\.[\w-]*cards?[\w-]*\s*\{(?:[^}]*?)(?:grid-template-columns\s*:\s*(?:repeat\(\s*3|1fr\s+1fr\s+1fr))", css, re.I))
    card_classes = re.findall(r'class="([^"]*card[^"]*)"', doc.html, re.I)
    if equal_three and len(card_classes) >= 3:
            add("D3", "H", "Three equal cards as the argument",
                "A 3-up equal card grid is doing the structural work.",
                "Asymmetric features, bento with hierarchy, or an editorial river.")

    # glassmorphism as default
    glass_blocks = re.findall(r"([^{}]*)\{[^}]*backdrop-filter\s*:[^;]*blur", css, re.I)
    glass_on_content = [b for b in glass_blocks
                        if not re.search(r"header|nav|toolbar|sticky|topbar", b, re.I)]
    if len(glass_blocks) >= 3 or len(glass_on_content) >= 2:
        add("E3", "H", "Glassmorphism as a default surface",
            f"{len(glass_blocks)} backdrop-blur surfaces ({len(glass_on_content)} on content, not chrome).",
            "Reserve glass for the single sticky chrome layer; content surfaces stay solid.")

    # fonts
    families = set()

    def _clean_family(text: str) -> list[str]:
        names = []
        for chunk in text.split(","):
            name = chunk.strip().strip("'\"")
            if not name or name.startswith("var(") or name.lower() in ("inherit", "initial", "unset", "serif", "sans-serif", "monospace", "system-ui", "-apple-system", "ui-monospace", "ui-sans-serif", "cursive", "fantasy"):
                continue
            names.append(name.lower())
        return names

    for match in re.finditer(r"font-family\s*:\s*([^;}]+)", css, re.I):
        declaration = match.group(1)
        declared_vars = re.findall(r"var\(--([\w-]*font[\w-]*)\)", declaration)
        names = _clean_family(declaration)
        for token_name in declared_vars:
            resolved = re.search(r"--" + re.escape(token_name) + r"\s*:\s*([^;}]+)", css, re.I)
            if resolved:
                names += _clean_family(resolved.group(1))
        families.update(names[:1] or [])  # first real name per declaration is the intent
    # also read --font-* token declarations directly (they are the source of truth)
    for match in re.finditer(r"--([\w-]*font[\w-]*)\s*:\s*([^;}]+)", css, re.I):
        names = _clean_family(match.group(2))
        if "mono" not in match.group(1).lower():
            families.update(names[:1])
        else:
            families.add("__mono__")
    weights = _distinct(css, r"font-weight\s*:\s*(\d{3})")
    if len(weights) > 4:
        add("B4b", "H", "Too many font weights",
            f"{len(weights)} distinct weights: {', '.join(sorted(weights))}.",
            "Beyond four weights is noise, not hierarchy.")

    if re.search(r"font-size\s*:\s*(4[0-9]|[5-9][0-9]|[1-9]\d{2})px", css) and \
            not re.search(r"letter-spacing\s*:\s*-\s*0?\.0[1-9]", css):
        add("B2", "H", "Large display without optical tracking",
            "Display sizes ≥ 40px but no negative letter-spacing.",
            "Display type needs −0.02 to −0.04em tracking.")

    if doc.inputs:
        real_inputs = [i for i in doc.inputs if i.get("type", "text").lower() not in ("hidden", "submit", "button", "reset", "image")]
        if real_inputs and doc.labels < len(real_inputs):
            add("G5", "H", "Inputs without labels",
                f"{len(real_inputs)} inputs vs {doc.labels} labels.",
                "Persistent labels above fields; placeholders are not labels.")

    for img in doc.imgs:
        if "alt" not in img:
            add("H1b", "H", "Image without alt", "An <img> is missing alt.",
                "Meaningful alt, or alt=\"\" for decorative.")
            break
    for img in doc.imgs:
        if img.get("alt", "").strip().lower() in GENERIC_ALT:
            add("H1c", "M", "Generic alt text", f"alt=\"{img.get('alt')}\" says nothing.",
                "Describe intent: 'Vista da barra ao entardecer'.")
            break

    # pure black/white pairing
    tokens = {m.group(1).lower(): "#" + m.group(2) for m in re.finditer(r"--([\w-]+)\s*:\s*#([0-9a-fA-F]{3,6})", doc.raw)}
    bg_token = next((tokens[k] for k in tokens if k in ("bg", "background", "ground")), None)
    ink_token = next((tokens[k] for k in tokens if k in ("ink", "text", "fg", "foreground")), None)
    if bg_token and ink_token:
        pure = {"#fff", "#ffffff", "#fafafa", "#fefefe", "#000", "#000000", "#0a0a0a"}
        if bg_token.lower() in pure and ink_token.lower() in pure:
            add("C2", "H", "Pure black on pure white",
                f"{ink_token} on {bg_token} — no atmosphere, no tint.",
                "Tint neutrals 0.005–0.02 chroma toward the brand hue.")

    # contrast audit on tokens
    roles = {
        "bg": ("bg", "background"),
        "surface": ("surface", "card"),
        "ink": ("ink", "text", "fg"),
        "muted": ("muted", "ink-muted", "text-muted"),
        "accent": ("accent", "primary"),
        "accent-ink": ("accent-ink", "on-accent", "on-primary"),
        "focus": ("focus", "ring"),
    }
    resolved: dict[str, str] = {}
    for role, aliases in roles.items():
        for alias in aliases:
            if alias in tokens:
                resolved[role] = tokens[alias]
                break
    pairs = [("ink", "bg", 4.5, "Body text"), ("ink", "surface", 4.5, "Text on surface"),
             ("muted", "bg", 4.5, "Muted text"), ("accent-ink", "accent", 4.5, "Text on accent"),
             ("focus", "bg", 3.0, "Focus ring")]
    for fg_role, bg_role, minimum, label in pairs:
        if fg_role in resolved and bg_role in resolved:
            ratio = contrast(resolved[fg_role], resolved[bg_role])
            if ratio + 1e-9 < minimum:
                add("C1", "C", "Contrast below AA",
                    f"{label}: {resolved[fg_role]} on {resolved[bg_role]} = {ratio:.2f}:1 (min {minimum}).",
                    "Fix the token pair; run theme.py check to verify.")

    # ---- structural anti-patterns (critical) ----
    if doc.forbidden:
        add("J1", "C", "Forbidden/TODO markers in markup",
            f"{len(doc.forbidden)} unfinished marker(s) in comments or markup.",
            "Remove TODOs and forbidden patterns before delivery. See defect catalog §H.")

    # ---- structure ----
    if not doc.has_doctype:
        add("H1d", "M", "Missing doctype", "No <!doctype html>.", "Add the HTML5 doctype.")
    if not doc.lang:
        add("H1e", "H", "Missing lang", "<html> has no lang attribute.",
            "Set lang to the copy language (pt-BR here).")
    pt_score = sum(1 for word in re.findall(r"\b\w+\b", text_lower) if word in PT_HINTS)
    if doc.lang and pt_score >= 6 and not doc.lang.lower().startswith("pt"):
        add("H1f", "H", "Language mismatch",
            f"Copy reads Portuguese but lang=\"{doc.lang}\".",
            "Set lang=\"pt-BR\" so screen readers and hyphenation behave.")
    if not doc.title:
        add("H1g", "H", "Missing title", "No <title> content.",
            "Title ≤ 60ch, specific to the page.")
    elif len(doc.title) > 70:
        add("H1h", "L", "Title too long", f"{len(doc.title)} characters.",
            "Keep ≤ 60–70ch.")
    description = doc.meta.get("description", "")
    if not description:
        add("H1i", "M", "Missing meta description", "No description meta tag.",
            "120–160ch that sells the page.")
    elif not (100 <= len(description) <= 170):
        add("H1j", "L", "Meta description length",
            f"{len(description)} characters.", "Aim for 120–160ch.")
    if "viewport" not in doc.meta or "width=device-width" not in doc.meta.get("viewport", ""):
        add("D1b", "H", "Missing responsive viewport",
            "No width=device-width viewport meta.", "Add the standard viewport meta.")

    h1_count = doc.heading_levels.count(1)
    if h1_count == 0:
        add("G4b", "H", "No h1", "The page has no level-1 heading.", "One h1 that states the thesis.")
    elif h1_count > 1:
        add("G4c", "H", "Multiple h1", f"{h1_count} h1 elements.", "One h1; sections use h2.")
    previous = 0
    for level in doc.heading_levels:
        if previous and level > previous + 1:
            add("G4d", "M", "Heading level skipped",
                f"h{previous} → h{level}.", "Keep heading order sequential.")
            break
        previous = level

    for tag, attrs in doc.tags:
        if tag in ("header", "nav", "main", "footer"):
            continue
    landmark_present = any(tag in ("header", "nav", "main", "footer") for tag, _ in doc.tags)
    if not landmark_present:
        add("G4e", "M", "No landmark elements", "No header/nav/main/footer.",
            "Use semantic landmarks; one <main>.")
    if not any(tag == "main" for tag, _ in doc.tags):
        add("G4f", "M", "No main landmark", "No <main> element.", "Wrap primary content in <main>.")
    if any(attrs.get("class", "").lower().find("skip") >= 0 for _, attrs in doc.tags):
        pass
    elif doc.anchors and not any("skip" in (a.get("href", "")).lower() or "skip" in (a.get("class", "")).lower() for a in doc.anchors):
        add("G4g", "L", "No skip link", "Keyboard users cannot skip the navigation.",
            "First focusable element: skip to content.")

    if doc.iconfont or re.search(r"fontawesome|font-awesome|material-icons", doc.html, re.I):
        add("E5", "H", "Icon font detected", "Icon fonts are a performance/render liability.",
            "Inline SVG icons, one stroke system.")
    if doc.emojis:
        icon_contexts = [c for _, c in doc.emojis if any(k in c for k in ("icon", "btn", "button", "cta", "feature", "card"))]
        if icon_contexts:
            add("E5b", "C", "Emoji used as icons",
                f"{len(icon_contexts)} emoji inside icon/button/card contexts.",
                "Inline SVG icons; emoji are not a design system.")
        else:
            add("E5c", "M", "Emoji in interface copy",
                f"{len(doc.emojis)} emoji found: {' '.join(e for e, _ in doc.emojis[:6])}.",
                "Replace decorative emoji with typographic or SVG marks.")

    # ---- spacing / typography scale ----
    sizes = _distinct(css, r"font-size\s*:\s*(\d+(?:\.\d+)?)(?:px|rem|em)")
    if len(sizes) > 9:
        add("B1", "M", "No deliberate type scale",
            f"{len(sizes)} distinct font sizes.",
            "Commit to one ratio with 5–8 steps.")

    spacing_values = set()
    for match in re.finditer(r"(?:margin|padding|gap|row-gap|column-gap)(?:-[a-z]+)?\s*:\s*([^;}]+)", css, re.I):
        for number in re.findall(r"(\d+(?:\.\d+)?)px", match.group(1)):
            spacing_values.add(number)
    if len(spacing_values) > 12:
        add("D2", "M", "Ad-hoc spacing",
            f"{len(spacing_values)} distinct px spacing values.",
            "Use a 4/8-point scale with 7–9 steps.")

    radii = _distinct(css, r"border-radius\s*:\s*([^;}]+)")
    if len(radii) > 4:
        add("E1", "M", "Radius system undefined",
            f"{len(radii)} distinct border-radius values.",
            "One radius logic; nested radius = outer − padding.")

    shadows = _distinct(css, r"box-shadow\s*:\s*([^;}]+)")
    if len(shadows) > 3:
        add("E2", "M", "Shadow soup", f"{len(shadows)} distinct box-shadows.",
            "One elevation logic for interactive layers only.")

    if len(re.findall(r"!important", css)) > 3:
        add("H5b", "M", "!important overuse", f"{len(re.findall(r'!important', css))} occurrences.",
            "Fix the cascade instead of forcing it.")

    inline_styles = len(re.findall(r'style="', doc.html))
    if inline_styles > 8:
        add("H5c", "M", "Inline style sprawl",
            f"{inline_styles} inline style attributes.",
            "Move to the token/class layer.")

    if len(doc.clickable_noninteractive) or doc.inline_handlers > 2:
        add("G4h", "H", "Non-semantic interactive elements",
            f"{len(doc.clickable_noninteractive)} div/span click targets, {doc.inline_handlers} inline handlers.",
            "Use <button>/<a>; keep keyboard and screen-reader semantics.")

    if re.search(r"cursor\s*:\s*pointer", css) and not doc.buttons:
        add("G4i", "M", "Pointer on non-button", "cursor: pointer with no button elements.",
            "Semantic buttons handle this for free.")

    if re.search(r"height\s*:\s*100vh", css) and not re.search(r"100svh|100dvh", css):
        add("D1c", "M", "100vh without svh/dvh",
            "Full-height sections use 100vh only — mobile browser chrome clips content.",
            "Use 100svh/100dvh with a 100vh fallback.")

    if "R$" in doc.text and re.search(r"R\$\s*\d{1,3}(,\d{3})+\.\d{2}", doc.text):
        add("I2b", "M", "Currency in US format",
            "Brazilian currency written with US separators.",
            "R$ 1.480,00 — dot thousands, comma decimals.")

    if re.search(r">\s*clique aqui\s*<", doc.html, re.I) or re.search(r">\s*saiba mais\s*<", doc.html, re.I):
        add("I3", "M", "Value-less CTA", "CTA labels like 'Clique aqui'/'Saiba mais'.",
            "Verb + object: 'Abrir meu diário', 'Reservar mesa'.")

    # dark mode inversion heuristic
    if re.search(r"@media[^{]*prefers-color-scheme\s*:\s*dark", css, re.I):
        dark_block_match = re.search(r"prefers-color-scheme\s*:\s*dark[^{]*\{(.*?\}\s*)\}", css, re.I | re.S)
        dark_block = dark_block_match.group(1) if dark_block_match else ""
        if re.search(r"#000000|#000\b", dark_block) and re.search(r"#ffffff|#fff\b", dark_block):
            add("C6", "M", "Dark mode inverted",
                "Dark scheme uses pure #000 + #fff — inversion, not re-derivation.",
                "Re-derive surfaces (elevation via lightness) from brand hue.")

    # performance hints
    if re.search(r"<script[^>]+src=\"https?://(?!fonts\.)", doc.html, re.I) and not re.search(r"<script[^>]+defer|<script[^>]+async", doc.html, re.I):
        add("H7", "M", "Blocking external script",
            "External JS without defer/async.", "Defer scripts; keep a static page framework-free.")
    if not re.search(r"font-display\s*:\s*swap", css, re.I) and re.search(r"@font-face", css, re.I):
        add("H3", "M", "Web font without swap", "@font-face without font-display: swap.", "Add swap + preconnect.")
    for tag, attrs in doc.tags:
        if tag == "img" and "width" not in attrs and "height" not in attrs:
            add("H4", "M", "Image without intrinsic size",
                "Image lacks width/height (layout shift risk).", "Reserve space with dimensions or aspect-ratio.")
            break
    if re.search(r"console\.log\(", doc.html):
        add("H6b", "L", "console.log left in", "Debug logging shipped.",
            "Remove before delivery.")
    if "TODO" in doc.html or "FIXME" in doc.html:
        add("H6c", "L", "TODO/FIXME shipped", "Unfinished markers in the artifact.",
            "Resolve or remove.")

    # transition / animation duration
    for match in re.finditer(r"(transition|animation)(?:-duration)?\s*:[^;}]*?(\d*\.?\d+)(ms|s)\b", css, re.I):
        value = float(match.group(2))
        seconds = value / 1000 if match.group(3).lower() == "ms" else value
        ambient = bool(re.search(r"infinite|ticker|marquee", match.group(0), re.I)) or \
            ("--dur-" in match.group(0)) or ("--ease" in match.group(0))
        if seconds > 0.8 and not ambient:
            add("F5b", "M", "Slow transition", f"{match.group(0).strip()} — over {seconds:.2f}s.",
                "UI feedback 160–320ms; editorial reveals ≤ 700ms; ambient loops are exempt.")
            break

    default_ease = len(re.findall(r"transition\s*:[^;}]*\b(ease|ease-in-out)\b", css, re.I))
    if default_ease >= 3 and not re.search(r"cubic-bezier", css, re.I):
        add("F1b", "M", "Default easing everywhere",
            f"{default_ease} transitions with default ease and no custom curves.",
            "Use custom cubic-beziers; default ease is the 'unstyled' tell.")

    total_hex = len(HEX_RE.findall(css))
    purples = [h for h in HEX_RE.findall(css) if is_purple_indigo("#" + h)]
    if total_hex >= 10 and len(purples) >= max(4, total_hex * 0.4):
        add("C4b", "M", "Palette dominated by purple/indigo",
            f"{len(purples)} of {total_hex} hex colors are purple/indigo.",
            "Palette should derive from the brand world, not the startup default.")

    deduped: list[Finding] = []
    seen: set[str] = set()
    for item in f:
        if item.code in seen:
            continue
        seen.add(item.code)
        deduped.append(item)
    return deduped


# ---------------------------------------------------------------- reporting

def score(findings: list[Finding]) -> int:
    penalty = sum(WEIGHTS[item.severity] for item in findings)
    return max(0, 100 - penalty)


def summarize(findings: list[Finding]) -> dict:
    counts = {level: 0 for level in SEVERITIES}
    for item in findings:
        counts[item.severity] += 1
    return {"critical": counts["C"], "high": counts["H"], "medium": counts["M"],
            "low": counts["L"], "index": score(findings), "findings": len(findings)}


def render(findings: list[Finding], summary: dict, paths: list[Path], verbose: bool = False) -> None:
    print("QILO slopscan")
    print("target:", ", ".join(str(p) for p in paths))
    print()
    if not findings:
        print("  no defects detected — now do the human checks (squint, thumb, stranger).")
    order = {"C": 0, "H": 1, "M": 2, "L": 3}
    for item in sorted(findings, key=lambda x: (order[x.severity], x.code)):
        location = f" (line {item.line})" if item.line else ""
        print(f"[{item.severity}] {item.code} · {item.title}{location}")
        print(f"      {item.detail}")
        if verbose or item.severity in ("C", "H"):
            print(f"      fix → {item.hint}")
        print()
    print(f"critical {summary['critical']} · high {summary['high']} · "
          f"medium {summary['medium']} · low {summary['low']} · static index {summary['index']}/100")
    if summary["critical"]:
        print("verdict: FAIL — fix every critical defect before shipping.")
    elif summary["high"] >= 3:
        print("verdict: RISKY — high-severity issues cap the rubric below 90.")
    elif summary["high"]:
        print("verdict: PASS with reservations — resolve high issues if time permits.")
    else:
        print("verdict: PASS (static) — the human perceptual tests still apply.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="QILO slopscan — static anti-slop detector")
    parser.add_argument("files", nargs="+", help="HTML/CSS files to scan")
    parser.add_argument("--strict", action="store_true", help="also fail on any high-severity finding")
    parser.add_argument("--json", action="store_true", help="emit JSON report")
    parser.add_argument("--verbose", action="store_true", help="show hints for every severity")
    parser.add_argument("--min-index", type=int, default=None, help="fail if static index is below this")
    args = parser.parse_args(argv)

    paths = [Path(p) for p in args.files]
    missing = [str(p) for p in paths if not p.exists()]
    if missing:
        print(f"error: file not found: {', '.join(missing)}", file=sys.stderr)
        return 2
    doc = extract_document(paths)
    findings = run_rules(doc)
    summary = summarize(findings)

    if args.json:
        print(json.dumps({"files": [str(p) for p in paths], "summary": summary,
                          "findings": [item.as_dict() for item in findings]}, indent=2))
    else:
        render(findings, summary, paths, verbose=args.verbose)

    if summary["critical"] > 0:
        return 1
    if args.strict and summary["high"] > 0:
        return 1
    if args.min_index is not None and summary["index"] < args.min_index:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

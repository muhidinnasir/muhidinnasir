"""Small SVG toolkit shared by the profile artwork scripts.

Text is shaped with HarfBuzz and written as outlines, because GitHub shows
README images in a sandbox where web fonts never load. Every file therefore
looks the same on every device, and the wording lives in <title> and alt text.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from html import escape
from pathlib import Path

import uharfbuzz as hb

FONT_DIR = Path(__file__).parent / "fonts"


@dataclass(frozen=True)
class Theme:
    """Colour tokens, taken from muhidin-portfolio.vercel.app."""

    name: str
    bg: str
    raised: str
    line: str
    line_strong: str
    fg: str
    muted: str
    subtle: str
    accent: str
    accent_fg: str


LIGHT = Theme(
    "light", "#f6f4ee", "#fbfaf6", "#dfddd6", "#c4c2ba",
    "#15150f", "#55544c", "#6b6a61", "#c43c17", "#ffffff",
)
DARK = Theme(
    "dark", "#0a0b0d", "#15171c", "#22242a", "#3b3d44",
    "#f1efe9", "#a8a69e", "#8a8880", "#ff6a3d", "#170a04",
)
THEMES = (LIGHT, DARK)

FACES = {
    "display": ("BricolageGrotesque.ttf", {"wght": 700, "opsz": 72, "wdth": 100}),
    "title": ("BricolageGrotesque.ttf", {"wght": 650, "opsz": 24, "wdth": 100}),
    "body": ("Geist.ttf", {"wght": 430}),
    "strong": ("Geist.ttf", {"wght": 600}),
}


@lru_cache(maxsize=None)
def _font(face: str) -> tuple[hb.Font, int]:
    filename, axes = FACES[face]
    hb_face = hb.Face((FONT_DIR / filename).read_bytes())
    font = hb.Font(hb_face)
    font.set_variations(axes)
    return font, hb_face.upem


def _shape(value: str, face: str):
    font, upem = _font(face)
    buf = hb.Buffer()
    buf.add_str(value)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    return font, upem, buf


def width(value: str, size: float, face: str = "body", tracking: float = 0) -> float:
    _, upem, buf = _shape(value, face)
    return sum(p.x_advance for p in buf.glyph_positions) * size / upem + tracking * len(value)


def _n(value: float) -> str:
    return f"{value:.1f}".rstrip("0").rstrip(".") or "0"


def text(
    value: str, x: float, y: float, size: float, fill: str,
    face: str = "body", anchor: str = "start", tracking: float = 0, extra: str = "",
) -> str:
    """Return `value` as one outlined <path> with its baseline at (x, y)."""
    font, upem, buf = _shape(value, face)
    if anchor != "start":
        x -= width(value, size, face, tracking) / (2 if anchor == "middle" else 1)
    scale = size / upem
    pen = x
    out: list[str] = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        if info.codepoint == 0:
            raise ValueError(f"{face} has no glyph for part of {value!r}")
        dx, dy = pen + pos.x_offset * scale, y - pos.y_offset * scale

        def pt(px: float, py: float, dx: float = dx, dy: float = dy) -> str:
            return f"{_n(dx + px * scale)} {_n(dy - py * scale)}"

        funcs = hb.DrawFuncs()
        funcs.set_move_to_func(lambda a, b, _: out.append(f"M{pt(a, b)}"))
        funcs.set_line_to_func(lambda a, b, _: out.append(f"L{pt(a, b)}"))
        funcs.set_quadratic_to_func(
            lambda a, b, c, d, _: out.append(f"Q{pt(a, b)} {pt(c, d)}"))
        funcs.set_cubic_to_func(
            lambda a, b, c, d, e, f, _: out.append(f"C{pt(a, b)} {pt(c, d)} {pt(e, f)}"))
        funcs.set_close_path_func(lambda _: out.append("Z"))
        font.draw_glyph(info.codepoint, funcs)
        pen += pos.x_advance * scale + tracking
    return f'<path fill="{fill}" {extra} d="{"".join(out)}"/>'


def rect(x, y, w, h, r=0, fill="none", stroke="", extra="") -> str:
    edge = f' stroke="{stroke}"' if stroke else ""
    return f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" rx="{r}" fill="{fill}"{edge} {extra}/>'


def circle(x, y, r, fill="none", stroke="", sw=1, extra="") -> str:
    edge = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{r}" fill="{fill}"{edge} {extra}/>'


def smooth(points: list[tuple[float, float]], tension: float = 0.5) -> str:
    """Path data for a curve with horizontal tangents through `points`."""
    d = f"M{_n(points[0][0])} {_n(points[0][1])}"
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        c = (x1 - x0) * tension
        d += f"C{_n(x0 + c)} {_n(y0)} {_n(x1 - c)} {_n(y1)} {_n(x1)} {_n(y1)}"
    return d


REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.moving{display:none}}"


def document(w: int, h: int, title: str, body: str, css: str = "", defs: str = "") -> str:
    label = escape(title, quote=True)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'fill="none" role="img" aria-label="{label}"><title>{label}</title>'
        f"<style>{css}{REDUCED}</style><defs>{defs}</defs>{body}</svg>\n"
    )

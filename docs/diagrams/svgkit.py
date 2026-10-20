"""Tiny SVG toolkit for the course concept diagrams.

Every diagram is generated from Python so it can be reviewed, diffed and
regenerated like any other source file. Run ``python3 make_diagrams.py``
from this folder to rebuild all SVG files.

Text widths are measured with the DejaVu Sans font so that a label that
would overflow its box stops the build instead of producing a broken figure.
"""

from __future__ import annotations

import os
from xml.sax.saxutils import escape

try:  # Pillow is only needed for the overflow check.
    from PIL import ImageFont
except ImportError:  # pragma: no cover
    ImageFont = None

WIDTH = 760
FONT = "DejaVu Sans, Verdana, Arial, Helvetica, sans-serif"
MONO = "DejaVu Sans Mono, Consolas, Menlo, monospace"

INK = "#1F2937"
MUTED = "#4B5563"
EDGE = "#6B7280"
ACCENT = "#C62828"

# kind -> (fill, stroke, legend text)
KINDS = {
    "host": ("#E8F0FB", "#2F6DB5", "Runs on the host PC (Ubuntu VM)"),
    "target": ("#E6F4EA", "#2E7D4F", "Runs on the Raspberry Pi"),
    "git": ("#FDF0E1", "#C26A12", "Tracked in git"),
    "file": ("#F4F4F5", "#6B7280", "Generated file (not in git)"),
    "fw": ("#F1E8FB", "#7B4FB8", "Closed Broadcom firmware"),
    "hw": ("#FFF8D6", "#A08000", "Hardware"),
    "warn": ("#FDECEC", "#C62828", "Common mistake"),
    "plain": ("#FFFFFF", "#6B7280", None),
}

_FONT_FILES = {
    (False, False): "DejaVuSans.ttf",
    (True, False): "DejaVuSans-Bold.ttf",
    (False, True): "DejaVuSansMono.ttf",
    (True, True): "DejaVuSansMono-Bold.ttf",
}
_font_cache: dict = {}


def text_width(text: str, size: float, bold: bool = False, mono: bool = False) -> float:
    """Width of ``text`` in SVG units, measured with DejaVu (fallback: estimate)."""
    if ImageFont is None:
        return len(text) * size * (0.62 if mono else 0.6)
    key = (bold, mono, size)
    if key not in _font_cache:
        try:
            _font_cache[key] = ImageFont.truetype(_FONT_FILES[(bold, mono)], int(round(size * 4)))
        except OSError:
            _font_cache[key] = None
    font = _font_cache[key]
    if font is None:
        return len(text) * size * (0.62 if mono else 0.6)
    return font.getlength(text) / 4


class Diagram:
    def __init__(self, name: str, title: str, subtitle: str | None, height: int):
        self.name = name
        self.title = title
        self.subtitle = subtitle
        self.height = height
        self.parts: list[str] = []
        self.colors_used: set[str] = set()
        self.kinds_used: list[str] = []
        self.problems: list[str] = []

    # ------------------------------------------------------------ helpers
    def _check(self, text: str, size: float, bold: bool, mono: bool, room: float, where: str):
        w = text_width(text, size, bold, mono)
        if w > room:
            self.problems.append(f"{self.name}: '{text}' is {w:.0f} wide, {where} has {room:.0f}")

    def _use_kind(self, kind: str):
        if KINDS[kind][2] and kind not in self.kinds_used:
            self.kinds_used.append(kind)

    def text(self, x, y, s, size=13, bold=False, color=INK, anchor="start", mono=False,
             italic=False, halo=False):
        fam = MONO if mono else FONT
        attrs = [f'x="{x:g}"', f'y="{y:g}"', f'font-family="{fam}"', f'font-size="{size:g}"',
                 f'fill="{color}"']
        if bold:
            attrs.append('font-weight="bold"')
        if italic:
            attrs.append('font-style="italic"')
        if anchor != "start":
            attrs.append(f'text-anchor="{anchor}"')
        attrs.append('xml:space="preserve"')
        if x - (text_width(s, size, bold, mono) if anchor == "end" else
                text_width(s, size, bold, mono) / 2 if anchor == "middle" else 0) < 4:
            self.problems.append(f"{self.name}: '{s}' starts outside the frame")
        right = x + (text_width(s, size, bold, mono) if anchor == "start" else
                     text_width(s, size, bold, mono) / 2 if anchor == "middle" else 0)
        if right > WIDTH - 4:
            self.problems.append(f"{self.name}: '{s}' runs past the right edge ({right:.0f})")
        if halo:  # white outline drawn first: works without paint-order support
            halo_attrs = [a for a in attrs if not a.startswith("fill=")] + [
                'fill="#FFFFFF"', 'stroke="#FFFFFF"', 'stroke-width="4"', 'stroke-linejoin="round"']
            self.parts.append(f'<text {" ".join(halo_attrs)}>{escape(s)}</text>')
        self.parts.append(f'<text {" ".join(attrs)}>{escape(s)}</text>')

    def box(self, x, y, w, title, lines=(), kind="plain", h=None, mono=False, align="center",
            title_mono=False, bold_border=False, dashed=False):
        """A rounded box with a bold title and optional body lines. Returns (x, y, w, h)."""
        lines = list(lines)
        if h is None:
            h = 33 + 17 * len(lines) if lines else 40
        fill, stroke, _ = KINDS[kind]
        self._use_kind(kind)
        sw = 2 if bold_border else 1.25
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        self.parts.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="8" '
                          f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dash}/>')
        room = w - 20
        if align == "center":
            tx, anchor = x + w / 2, "middle"
        else:
            tx, anchor = x + 12, "start"
        ty = y + (21 if lines else h / 2 + 5)
        self._check(title, 13.5, True, title_mono, room, f"box '{title}'")
        self.text(tx, ty, title, size=13.5, bold=True, anchor=anchor, mono=title_mono)
        for i, line in enumerate(lines):
            self._check(line, 12.5, False, mono, room, f"box '{title}'")
            self.text(tx, y + 39 + 17 * i, line, size=12.5, color=MUTED if not mono else INK,
                      anchor=anchor, mono=mono)
        if y + h > self.height - 8:
            self.problems.append(f"{self.name}: box '{title}' ends at {y + h}, frame is {self.height}")
        return (x, y, w, h)

    def container(self, x, y, w, h, label, kind="plain", sublabel=None, label_right=False):
        fill, stroke, _ = KINDS[kind]
        self._use_kind(kind)
        self.parts.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="10" '
                          f'fill="{fill}" fill-opacity="0.45" stroke="{stroke}" stroke-width="1.5"/>')
        self._check(label, 14, True, False, w - 24, f"container '{label}'")
        if label_right:
            self.text(x + w - 12, y + 22, label, size=14, bold=True, color=stroke, anchor="end")
        else:
            self.text(x + 12, y + 22, label, size=14, bold=True, color=stroke)
        if sublabel:
            self.text(x + w - 12, y + 22, sublabel, size=11.5, color=MUTED, anchor="end")
        if y + h > self.height - 8:
            self.problems.append(f"{self.name}: container '{label}' ends at {y + h}")

    def arrow(self, points, color=EDGE, dashed=False, both=False, width=1.5):
        self.colors_used.add(color)
        mid = self._marker_id(color)
        d = "M" + " L".join(f"{px:g} {py:g}" for px, py in points)
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        start = f' marker-start="url(#{mid})"' if both else ""
        self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"'
                          f'{dash} marker-end="url(#{mid})"{start}/>')

    def label(self, x, y, s, anchor="middle", color=MUTED, size=11.5, mono=False, bold=False):
        """Small text with a white halo, for labels next to arrows."""
        self.text(x, y, s, size=size, color=color, anchor=anchor, mono=mono, bold=bold, halo=True)

    def line(self, x1, y1, x2, y2, color=EDGE, width=1.25, dashed=False):
        dash = ' stroke-dasharray="4 4"' if dashed else ""
        self.parts.append(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{color}" '
                          f'stroke-width="{width}"{dash}/>')

    def rect(self, x, y, w, h, fill="none", stroke=EDGE, rx=4, width=1.25):
        self.parts.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" '
                          f'fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def circle(self, cx, cy, r, fill, stroke=EDGE):
        self.parts.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="{fill}" stroke="{stroke}" stroke-width="1.25"/>')

    def step(self, cx, cy, n, color="#2F6DB5"):
        """Numbered circle used to mark the order of steps."""
        self.parts.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="11" fill="{color}"/>')
        self.parts.append(f'<text x="{cx:g}" y="{cy + 4.5:g}" font-family="{FONT}" font-size="12" '
                          f'font-weight="bold" fill="#FFFFFF" text-anchor="middle">{n}</text>')

    @staticmethod
    def _marker_id(color):
        return "arrow-" + color.lstrip("#").lower()

    # ------------------------------------------------------------ output
    def legend(self, y, kinds=None):
        kinds = kinds or self.kinds_used
        x = 24
        for k in kinds:
            fill, stroke, text = KINDS[k]
            w = 26 + text_width(text, 11.5) + 22
            if x + w > WIDTH - 16:
                x = 24
                y += 22
            self.parts.append(f'<rect x="{x}" y="{y - 10}" width="16" height="12" rx="3" fill="{fill}" '
                              f'stroke="{stroke}" stroke-width="1.25"/>')
            self.text(x + 22, y, text, size=11.5, color=MUTED)
            x += w

    def svg(self) -> str:
        markers = "".join(
            f'<marker id="{self._marker_id(c)}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>'
            for c in sorted(self.colors_used))
        head = [f'<text x="24" y="32" font-family="{FONT}" font-size="17" font-weight="bold" '
                f'fill="{INK}">{escape(self.title)}</text>']
        self._check(self.title, 17, True, False, WIDTH - 48, "title")
        if self.subtitle:
            head.append(f'<text x="24" y="52" font-family="{FONT}" font-size="12.5" fill="{MUTED}">'
                        f'{escape(self.subtitle)}</text>')
            self._check(self.subtitle, 12.5, False, False, WIDTH - 48, "subtitle")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {self.height}" '
                f'width="{WIDTH}" height="{self.height}" role="img" aria-label="{escape(self.title)}">\n'
                f'<title>{escape(self.title)}</title>\n'
                f'<defs>{markers}</defs>\n'
                f'<rect width="{WIDTH}" height="{self.height}" fill="#FFFFFF"/>\n'
                + "\n".join(head + self.parts) + "\n</svg>\n")

    def save(self, folder: str) -> str:
        path = os.path.join(folder, self.name + ".svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(self.svg())
        return path

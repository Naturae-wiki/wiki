"""Twentieth-century physics: a timeline in four lanes, 1932 to 1998.

Used by content/history-and-philosophy-of-physics/history-of-physics/twentieth-century-physics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/history-of-physics/twentieth-century-timeline.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 780, 440
X0, X1 = 92, 750                            # pixels for 1930 and 2000
LANES = [                                   # name, colour, y, marker, events (year, label, level, side)
    ("Particles", GREEN, 92, "diamond", [
        (1932, "neutron, positron", -2), (1938, "fission", -1), (1947, "pion", -1),
        (1957, "parity violated", -1), (1964, "quark model", 1), (1974, "charm", -1),
        (1983, "W and Z", 1), (1995, "top quark", -1, "end")]),
    ("Fields", RED, 188, "circle", [
        (1935, "Yukawa", -1), (1948, "QED", -1), (1954, "Yang-Mills", 1),
        (1964, "mass for gauge fields", -1), (1967, "electroweak", 2),
        (1973, "asymptotic freedom", 1)]),
    ("Matter", BLUE, 296, "square", [
        (1935, "London theory", -1), (1950, "Ginzburg-Landau", 1), (1957, "BCS theory", -1),
        (1971, "Wilson", 1), (1980, "quantum Hall", -1), (1986, "high-Tc", 1),
        (1995, "atom condensate", 2, "end")]),
    ("Universe", INK, 394, "triangle", [
        (1948, "relic radiation predicted", -1), (1965, "and observed", 1),
        (1998, "accelerating expansion", -1, "end")]),
]


def px(year):
    return X0 + (year - 1930) / 70 * (X1 - X0)


def mark(kind, x, y, color):
    if kind == "circle":
        return f'<circle cx="{x:.1f}" cy="{y}" r="5" fill="{color}"/>'
    if kind == "square":
        return f'<rect x="{x - 4.5:.1f}" y="{y - 4.5}" width="9" height="9" fill="{color}"/>'
    if kind == "triangle":
        return f'<path d="M{x:.1f} {y - 7}l6 11h-12z" fill="{color}"/>'
    return f'<path d="M{x:.1f} {y - 6.5}l6.5 6.5l-6.5 6.5l-6.5 -6.5z" fill="{color}"/>'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for year in range(1930, 2001, 10):
    o.append(f'<path d="M{px(year):.1f} 28V426" stroke="{INK}" stroke-width="0.5" stroke-opacity="0.35"/>'
             f'<text x="{px(year):.1f}" y="18" text-anchor="middle">{year}</text>')
for name, color, y, kind, events in LANES:
    o.append(f'<path d="M{X0} {y}H{X1}" stroke="{color}" stroke-width="2"/>'
             f'<text x="10" y="{y + 4}" font-weight="bold">{name}</text>')
    marks = []
    for year, label, level, *side in events:
        x, text = px(year), f"{year} {label}"
        base = y - 12 + 17 * (level + 1) if level < 0 else y + 21 + 17 * (level - 1)
        w = 7.0 * len(text) + 4
        rx = x + 7 - w if side else x - 7
        o.append(f'<rect x="{rx:.1f}" y="{base - 11}" width="{w:.1f}" height="15" fill="white"/>')
        if abs(level) > 1:
            o.append(f'<path d="M{x:.1f} {y}V{base + 3 if level < 0 else base - 11}" stroke="{color}"/>')
        o.append(f'<text x="{rx + w - 4 if side else rx + 2:.1f}" y="{base}"'
                 f'{" text-anchor=" + chr(34) + "end" + chr(34) if side else ""}>{text}</text>')
        marks.append(mark(kind, x, y, color))
    o += marks
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

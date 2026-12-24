"""Birth of modern physics: a timeline in three lanes, 1896 to 1927.

Used by content/history-and-philosophy-of-physics/history-of-physics/birth-of-modern-physics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/history-of-physics/modern-physics-timeline.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 750, 338
X0, X1 = 92, 682                            # pixels for 1895 and 1930
LANES = [                                   # name, colour, y, marker, events (year, label lines, level, side)
    ("Atoms", GREEN, 96, "diamond", [
        (1896, ["Becquerel rays"], -3), (1897, ["electron"], -1), (1898, ["radium, polonium"], 1),
        (1902, ["transmutation"], -2), (1911, ["nucleus"], -1), (1913, ["Bohr atom"], 1)]),
    ("Quanta", RED, 196, "circle", [
        (1900, ["Planck's law"], -1), (1905, ["light quanta"], 1), (1907, ["heat capacity"], -1),
        (1923, ["Compton effect"], 1, "end"), (1924, ["de Broglie"], -1, "end"),
        (1925, ["matrix mechanics"], -1), (1927, ["uncertainty"], 1)]),
    ("Relativity", BLUE, 280, "square", [
        (1905, ["special theory"], 1), (1915, ["general theory"], 1), (1919, ["eclipse test"], -1)]),
]


def px(year):
    return X0 + (year - 1895) / 35 * (X1 - X0)


def mark(kind, x, y, color):
    if kind == "circle":
        return f'<circle cx="{x:.1f}" cy="{y}" r="5" fill="{color}"/>'
    if kind == "square":
        return f'<rect x="{x - 4.5:.1f}" y="{y - 4.5}" width="9" height="9" fill="{color}"/>'
    return f'<path d="M{x:.1f} {y - 6.5}l6.5 6.5l-6.5 6.5l-6.5 -6.5z" fill="{color}"/>'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for year in range(1895, 1931, 5):
    o.append(f'<path d="M{px(year):.1f} 28V312" stroke="{INK}" stroke-width="0.5" stroke-opacity="0.35"/>'
             f'<text x="{px(year):.1f}" y="18" text-anchor="middle">{year}</text>')
for name, color, y, kind, events in LANES:
    o.append(f'<path d="M{X0} {y}H{X1}" stroke="{color}" stroke-width="2"/>'
             f'<text x="10" y="{y + 4}" font-weight="bold">{name}</text>')
    marks = []
    for year, lines, level, *side in events:
        x, n = px(year), len(lines)
        base = y - 12 - 16 * (-level - 1) - 14 * (n - 1) if level < 0 else y + 21 + 16 * (level - 1)
        text = [f"{year} {lines[0]}", *lines[1:]]
        w = 7.0 * max(map(len, text)) + 4
        rx = x + 7 - w if side else x - 7
        o.append(f'<rect x="{rx:.1f}" y="{base - 11}" width="{w:.1f}" height="{14 * n + 1}" fill="white"/>')
        if abs(level) > 1:
            o.append(f'<path d="M{x:.1f} {y}V{base + 3 if level < 0 else base - 11}" stroke="{color}"/>')
        o += [f'<text x="{rx + 2:.1f}" y="{base + 14 * i}">{s}</text>' for i, s in enumerate(text)]
        marks.append(mark(kind, x, y, color))
    o += marks
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

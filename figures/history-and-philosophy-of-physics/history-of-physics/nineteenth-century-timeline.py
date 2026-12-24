"""Nineteenth-century physics: a timeline in three lanes, and the coincidence that joined two of them.

Top: dated steps in heat, in electricity and light, and the two "clouds". Bottom: the electrical
constant of Weber and Kohlrausch (1856) on one axis with two optical speeds of light of the period
and the modern value.
Used by content/history-and-philosophy-of-physics/history-of-physics/nineteenth-century-classical-physics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/history-of-physics/nineteenth-century-timeline.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 470
X0, X1 = 118, 690                           # pixels for 1800 and 1900

LANES = [                                   # name, colour, y of the line, marker, events
    ("Heat", RED, 78, "circle", [
        (1824, "Carnot", -1), (1848, "Thomson:", -1, "absolute scale"), (1865, "Clausius:", 1, "entropy"),
        (1877, "Boltzmann:", -1, "microstates")]),
    ("Electricity", BLUE, 178, "square", [
        (1800, "Volta: pile", -1), (1820, "Oersted", 1), (1831, "Faraday: induction", -1),
        (1856, "Weber and", 1, "Kohlrausch"), (1865, "Maxwell: field theory", -1)]),
    ("Clouds", GREEN, 278, "diamond", [
        (1819, "Dulong and Petit:", -1, "heat capacities"), (1887, "Michelson", -1, "and Morley"),
        (1900, "Kelvin's", 1, "lecture")]),
]


def px(year):
    return X0 + (year - 1800) / 100 * (X1 - X0)


def mark(kind, x, y, color):
    if kind == "circle":
        return f'<circle cx="{x:.1f}" cy="{y}" r="5" fill="{color}"/>'
    if kind == "square":
        return f'<rect x="{x - 4.5:.1f}" y="{y - 4.5}" width="9" height="9" fill="{color}"/>'
    return f'<path d="M{x:.1f} {y - 6.5}l6.5 6.5l-6.5 6.5l-6.5 -6.5z" fill="{color}"/>'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for year in range(1800, 1901, 20):
    o.append(f'<path d="M{px(year):.1f} 34V318" stroke="{INK}" stroke-width="0.5" stroke-opacity="0.35"/>'
             f'<text x="{px(year):.1f}" y="24" text-anchor="middle">{year}</text>')
for name, color, y, kind, events in LANES:
    o.append(f'<path d="M{X0} {y}H{X1}" stroke="{color}" stroke-width="2"/>'
             f'<text x="14" y="{y + 4}" font-weight="bold">{name}</text>')
    if name == "Electricity":
        o.append(f'<text x="14" y="{y + 20}" font-weight="bold">and light</text>')
    for year, text, side, *more in events:
        x = px(year)
        lines = [text, *more]
        lines[0] = f"{year} {lines[0]}"
        ys = ([y - 12 - 14 * (len(lines) - 1 - i) for i in range(len(lines))] if side < 0
              else [y + 21 + 14 * i for i in range(len(lines))])
        w = 6.9 * max(map(len, lines)) + 4
        anchor, tx, rx = ("end", x + 8, x + 10 - w) if year > 1885 else ("start", x - 5, x - 7)
        o.append(f'<rect x="{rx:.1f}" y="{ys[0] - 11}" width="{w:.1f}" height="{14 * len(lines)}" fill="white"/>')
        o += [f'<text x="{tx:.1f}" y="{yy}" text-anchor="{anchor}">{s}</text>' for yy, s in zip(ys, lines)]
        o.append(mark(kind, x, y, color))

# --- Bottom: speeds in 1000 km/s ---
V0, V1, YB = 294, 320, 410


def vx(v):
    return X0 + (v - V0) / (V1 - V0) * (X1 - X0)


o.append(f'<path d="M{X0} {YB}H{X1}" stroke="{INK}"/>')
for v in range(295, 321, 5):
    o.append(f'<path d="M{vx(v):.1f} {YB}v5" stroke="{INK}"/><text x="{vx(v):.1f}" y="{YB + 19}" text-anchor="middle">{v}</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{YB + 42}" text-anchor="middle">speed (1000 km/s)</text>')
for v, text, color, kind, dx in ((298, "Foucault 1862, light", INK, "circle", -4), (310.74, "Weber and Kohlrausch 1856, electrical", BLUE, "square", 0),
                                 (315, "Fizeau 1849, light", INK, "circle", 0)):
    x = vx(v)
    level = 360 if kind == "square" else 385
    o.append(f'<path d="M{x:.1f} {level + 4}V{YB - 6}" stroke="{color}"/>' + mark(kind, x, YB, color))
    o.append(f'<text x="{x + dx:.1f}" y="{level}" text-anchor="{"end" if v < 300 else "middle"}">{text}</text>')
x = vx(299.792)
o.append(f'<path d="M{x:.1f} 372V{YB + 5}" stroke="{RED}" stroke-width="2" stroke-dasharray="5 3"/>'
         f'<text x="{x:.1f}" y="366" text-anchor="middle">modern</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

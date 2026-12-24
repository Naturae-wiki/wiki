"""The ladder of sizes in planet formation, from dust to planets.

Horizontal axis: size (diameter) on a logarithmic scale, from 0.1 micrometre to 10^6 km. Each
bar spans the sizes covered by one growth stage, with its approximate duration: dust sticking
into pebbles, the formation of kilometre-sized planetesimals, runaway growth to about 1000 km,
oligarchic growth to Moon- to Mars-sized embryos, and the giant-impact stage that makes rocky
planets. The diameters of the Earth and Jupiter are marked for scale. The positions are computed
from the sizes in metres.
Used by content/astrophysics/planetary-systems-and-exoplanets/planet-formation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/planetary-systems-and-exoplanets/growth-ladder.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
X0, X1 = 40, 610            # pixel columns of the axis ends
L0, L1 = -7, 9              # log10(size / m) at the axis ends
AXIS_Y = 250
# (smallest size in m, largest size in m, label, duration, colour, dash pattern)
STAGES = [
    (1e-7, 1e-2, "dust sticks into pebbles", "~1000 yr", OCHRE, ""),
    (1e-2, 1e3, "pebbles to planetesimals", "uncertain", GREEN, "6 3"),
    (1e3, 1e6, "runaway growth", "10⁴–10⁵ yr", BLUE, ""),
    (1e6, 6.8e6, "oligarchic growth", "~10⁵ yr", RED, "6 3"),
    (6.8e6, 1.3e7, "giant impacts", "10–100 Myr", INK, "2 3"),
]
MARKS = [(1.2742e7, "Earth"), (1.3982e8, "Jupiter")]   # diameters in m


def px(size_m):
    return X0 + (log10(size_m) - L0) / (L1 - L0) * (X1 - X0)


def main():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    s.append(f'<line x1="{X0}" y1="{AXIS_Y}" x2="{X1}" y2="{AXIS_Y}" stroke="{INK}"/>')
    ticks = [(1e-6, "1 μm"), (1e-3, "1 mm"), (1, "1 m"), (1e3, "1 km"), (1e6, "1000 km"), (1e9, "10⁶ km")]
    for size, label in ticks:
        x = px(size)
        s.append(f'<line x1="{x:.0f}" y1="{AXIS_Y}" x2="{x:.0f}" y2="{AXIS_Y + 6}" stroke="{INK}"/>')
        s.append(f'<text x="{x:.0f}" y="{AXIS_Y + 20}" text-anchor="middle">{label}</text>')
    s.append(f'<text x="{(X0 + X1) // 2}" y="{AXIS_Y + 40}" text-anchor="middle">size of the largest bodies (diameter, log scale)</text>')
    for k, (a, b, label, dur, col, dash) in enumerate(STAGES):
        y = 30 + 38 * k
        xa, xb = px(a), px(b)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.append(f'<line x1="{xa:.0f}" y1="{y}" x2="{xb:.0f}" y2="{y}" stroke="{col}" stroke-width="6"{d}/>')
        s.append(f'<line x1="{xa:.0f}" y1="{y - 7}" x2="{xa:.0f}" y2="{y + 7}" stroke="{col}" stroke-width="1.5"/>')
        s.append(f'<line x1="{xb:.0f}" y1="{y - 7}" x2="{xb:.0f}" y2="{y + 7}" stroke="{col}" stroke-width="1.5"/>')
        if xb < 420:
            s.append(f'<text x="{xb + 8:.0f}" y="{y + 4}">{label}, {dur}</text>')
        else:
            s.append(f'<text x="{xa - 8:.0f}" y="{y + 4}" text-anchor="end">{label}, {dur}</text>')
    for size, name in MARKS:
        x = px(size)
        s.append(f'<line x1="{x:.0f}" y1="{AXIS_Y - 22}" x2="{x:.0f}" y2="{AXIS_Y}" stroke="{INK}" stroke-dasharray="3 3"/>')
        s.append(f'<path d="M{x:.0f} {AXIS_Y}l-4 -8h8z" fill="{INK}"/>')
        s.append(f'<text x="{x:.0f}" y="{AXIS_Y - 26}" text-anchor="middle">{name}</text>')
    s.append('</svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(s) + "\n")


if __name__ == "__main__":
    main()

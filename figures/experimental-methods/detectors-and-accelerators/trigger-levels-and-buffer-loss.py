"""Two-level trigger with round LHC-like numbers, and events lost by a buffered readout.

Right: lost fraction (1 - r) r^K / (1 - r^(K+1)) against the load r for K = 1, 2, 4, 8
(random arrivals, exponentially distributed readout times).
Used by content/experimental-methods/detectors-and-accelerators/trigger-and-data-acquisition.md.
Writes a small hand-built SVG next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 340
EVENT = 1e6                                          # bytes per event


def loss(r, k):
    return 1 / (k + 1) if abs(r - 1) < 1e-9 else (1 - r) * r ** k / (1 - r ** (k + 1))


def si(v, unit):
    for p, s in ((1e12, "T"), (1e9, "G"), (1e6, "M"), (1e3, "k")):
        if v >= p:
            return f"{v / p:g} {s}{unit}"


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     '<g text-anchor="middle">']
boxes = [("detector", ""), ("pipeline memory", "holds 100 crossings"),
         ("event building and", "high-level trigger"), ("storage", "")]
rates = [4e7, 1e5, 1e3]
CX = 100
ys = [14, 84, 180, 276]
hs = [30, 46, 46, 30]
for (a, b), y, h in zip(boxes, ys, hs):
    o.append(f'<rect x="{CX - 80}" y="{y}" width="160" height="{h}" rx="4" fill="#eef1ee" stroke="{INK}"/>'
             f'<text x="{CX}" y="{y + 20}">{a}</text>' + (f'<text x="{CX}" y="{y + 38}">{b}</text>' if b else ""))
o.append("</g>")
for i, r in enumerate(rates):
    y0, y1 = ys[i] + hs[i], ys[i + 1]
    o.append(f'<path d="M{CX} {y0}V{y1 - 1}m-4 -7l4 7l4 -7" fill="none" stroke="{INK}" '
             f'stroke-width="{[6, 3, 1.5][i]}"/>')
    o.append(f'<text x="{CX + 12}" y="{(y0 + y1) / 2 + 5:.0f}">{si(r, "Hz")}, {si(r * EVENT, "B/s")}</text>')
o.append(f'<rect x="232" y="84" width="80" height="46" rx="4" fill="none" stroke="{RED}" '
         f'stroke-width="1.8"/><g text-anchor="middle" fill="{RED}"><text x="272" y="104">level 1</text>'
         f'<text x="272" y="122">2.5 µs</text></g>'
         f'<path d="M180 29H272V83m-4 -7l4 7l4 -7" fill="none" stroke="{RED}" stroke-dasharray="5 3"/>'
         f'<path d="M232 107H181m7 -4l-7 4l7 4" fill="none" stroke="{RED}"/>'
         f'<text x="196" y="22" fill="{RED}">coarse data</text>'
         f'<text x="185" y="99" fill="{RED}">accept</text>')

X = lambda r: 400 + 200 * r / 1.2
Y = lambda p: 282 - 246 * p / 0.6
o.append(f'<path d="M400 36V282H604' + "".join(f"M400 {Y(p):.1f}h-4" for p in (0, .2, .4, .6))
         + "".join(f"M{X(r):.1f} 282v4" for r in (0, .5, 1)) + f'" fill="none" stroke="{INK}"/>')
for k, c, d in ((1, RED, "none"), (2, INK, "8 4"), (4, BLUE, "4 3"), (8, GREEN, "1.5 3")):
    pts = " ".join(f"{X(i / 40):.1f},{Y(loss(i / 40, k)):.1f}" for i in range(49))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="{d}"/>')
    if k != 2:
        o.append(f'<circle cx="{X(.5)}" cy="{Y(loss(.5, k)):.1f}" r="4.5" fill="{c}"/>')
    o.append(f'<text x="{X(1.2) + 7:.0f}" y="{Y(loss(1.2, k)) + 5:.1f}" fill="{c}">K = {k}</text>')
o.append('<g text-anchor="middle">' + "".join(f'<text x="{X(r):.0f}" y="301">{r:g}</text>' for r in (0, .5, 1))
         + '<text x="500" y="325">load ρ = nτ</text>'
         '<text transform="translate(358 160) rotate(-90)">fraction of events lost</text></g>')
o += [f'<text x="393" y="{Y(p) + 5:.0f}" text-anchor="end">{p:g}</text>' for p in (0, .2, .4, .6)]
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

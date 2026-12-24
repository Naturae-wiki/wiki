"""Schmidt values of the nuclear magnetic moment, compared with measured moments.

One unpaired nucleon with orbital number l and total angular momentum j carries the moment
  mu = (j - 1/2) g_l + g_s/2                       for j = l + 1/2 (solid line),
  mu = j/(j + 1) [(j + 3/2) g_l - g_s/2]           for j = l - 1/2 (dashed line),
in nuclear magnetons. Left: odd proton. Right: odd neutron. Points: measured moments of odd-A
ground states; filled circles belong to the solid line, open squares to the dashed one.
Used by content/nuclear-physics/nuclear-properties/nuclear-electromagnetic-moments.md.

Run: python figures/nuclear-physics/nuclear-properties/schmidt-lines.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 700, 360
Y0, Y1 = 300, 34
GS = {"p": 5.5857, "n": -3.8261}
GL = {"p": 1.0, "n": 0.0}
# label, 2j, l, measured moment in nuclear magnetons, label offset (dx, dy)
DATA = {"p": [("¹H", 1, 0, 2.793, 7, 14), ("¹⁵N", 1, 1, -0.283, 8, 11), ("⁷Li", 3, 1, 3.256, 8, 8),
              ("³⁹K", 3, 2, 0.391, 8, -5), ("¹⁷F", 5, 2, 4.721, 6, 14), ("¹²¹Sb", 5, 2, 3.358, 8, 5),
              ("⁵¹V", 7, 3, 5.146, 8, 6), ("¹³⁹La", 7, 4, 2.779, 8, 2), ("⁹³Nb", 9, 4, 6.163, -4, 18),
              ("²⁰⁹Bi", 9, 5, 4.092, -14, -10)],
        "n": [("³He", 1, 0, -2.128, 8, 12), ("¹³C", 1, 1, 0.702, 4, -9), ("²⁰⁷Pb", 1, 1, 0.591, 7, 14),
              ("⁹Be", 3, 1, -1.177, 8, 4), ("¹³⁷Ba", 3, 2, 0.937, 8, 1), ("¹⁷O", 5, 2, -1.894, 7, -7),
              ("⁹¹Zr", 5, 2, -1.302, 8, 2), ("⁴¹Ca", 7, 3, -1.594, 8, 1), ("⁸⁷Sr", 9, 4, -1.093, -14, -10)]}


def schmidt(kind, j, l):
    if j > l:
        return (j - 0.5) * GL[kind] + GS[kind] / 2
    return j / (j + 1) * ((j + 1.5) * GL[kind] - GS[kind] / 2)


PANEL = {"p": (52, "odd proton (odd Z, even N)", -1, 7), "n": (404, "odd neutron (even Z, odd N)", -3, 3)}
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for kind, (left, title, lo, hi) in PANEL.items():
    def x(j): return left + 24 + (j - 0.5) / 4 * 230
    def y(m): return Y0 - (m - lo) / (hi - lo) * (Y0 - Y1)
    ticks = "".join(f"M{x(k / 2):.1f} {Y0}v4" for k in range(1, 10, 2))
    ticks += "".join(f"M{left} {y(m):.1f}h-4" for m in range(lo, hi + 1))
    out.append(f'<g fill="none" stroke="{INK}"><path d="M{left} {Y1 - 6}V{Y0}h284{ticks}"/>'
               f'<path d="M{left} {y(0):.1f}h284" stroke-width=".6" stroke-dasharray="1 4"/></g>')
    js = [k / 2 for k in range(1, 10, 2)]
    for sign, color, dash in ((1, BLUE, ""), (-1, RED, ' stroke-dasharray="7 4"')):
        # the formulas are smooth in j, so the values at half-integer j are joined by a curve
        fine = [0.5 + i / 10 for i in range(41)]
        pts = " ".join(f"{x(j):.1f},{y(schmidt(kind, j, j - sign * 0.5)):.1f}" for j in fine)
        out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"{dash}/>')
    for name, k, l, mu, dx, dy in DATA[kind]:
        j = k / 2
        if j > l:
            out.append(f'<circle cx="{x(j):.1f}" cy="{y(mu):.1f}" r="4.5" fill="{BLUE}"/>')
        else:
            out.append(f'<rect x="{x(j) - 4:.1f}" y="{y(mu) - 4:.1f}" width="8" height="8" fill="#fff" '
                       f'stroke="{RED}" stroke-width="2"/>')
        out.append(f'<text x="{x(j) + dx:.1f}" y="{y(mu) + dy:.1f}" font-size="11">{name}</text>')
    out.append('<g text-anchor="middle">')
    for k in range(1, 10, 2):
        out.append(f'<text x="{x(k / 2):.1f}" y="{Y0 + 18}">{k}/2</text>')
    out.append(f'<text x="{left + 142}" y="{Y0 + 38}">nuclear spin I = j</text>')
    out.append(f'<text x="{left + 142}" y="16" font-weight="bold">{title}</text>')
    out.append(f'<text transform="translate({left - 34} 167) rotate(-90)">magnetic moment (nuclear magnetons)</text>')
    out.append('</g><g text-anchor="end">')
    for m in range(lo, hi + 1):
        out.append(f'<text x="{left - 7}" y="{y(m) + 4:.1f}">{str(m).replace("-", "−")}</text>')
    out.append("</g>")
# line labels
out.append(f'<text x="98" y="78" fill="{BLUE}">j = l + 1/2</text><text x="225" y="246" fill="{RED}">j = l − 1/2</text>')
out.append(f'<text x="560" y="284" fill="{BLUE}">j = l + 1/2</text><text x="560" y="78" fill="{RED}">j = l − 1/2</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

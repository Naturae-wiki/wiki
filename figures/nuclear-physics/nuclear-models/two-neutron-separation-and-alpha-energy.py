"""Closed neutron shells in measured masses.

Left: two-neutron separation energy S_2n of even-even calcium, tin and lead isotopes against neutron number.
Right: energy released in the alpha decay of even-even polonium isotopes (Z = 84); the jump lies between
N = 126 and N = 128. All values computed from the measured atomic masses of AME2020, as tabulated in the
public-domain Python package "periodictable" (values marked there as extrapolated are left out).
Used by content/nuclear-physics/nuclear-models/magic-numbers.md.

Writes a small hand-built SVG next to this script.
Run: python figures/nuclear-physics/nuclear-models/two-neutron-separation-and-alpha-energy.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
# first neutron number (steps of 2) and the energies in MeV
S2N = [("calcium, Z = 20", GREEN, "square", 18, [31.75, 28.93, 19.84, 19.06, 17.81, 17.23, 11.51, 10.82, 7.04, 4.49]),
       ("tin, Z = 50", BLUE, "circle", 52, [23.93, 22.84, 21.87, 20.86, 19.91, 18.96, 18.05, 17.11, 16.27, 15.59,
                                          14.98, 14.43, 13.93, 13.49, 12.91, 12.56, 6.03]),
       ("lead, Z = 82", RED, "triangle", 102, [20.37, 19.77, 19.27, 18.75, 18.28, 17.80, 17.28, 16.86, 16.33, 15.83,
                                            15.31, 14.82, 14.11, 9.12, 8.96, 8.78])]
Q_ALPHA = [6.66, 6.31, 5.98, 5.70, 5.48, 5.33, 5.22, 5.41, 8.95, 7.83, 6.91, 6.11]      # N = 112, 114, ...
W, H, Y0, Y1 = 720, 320, 264, 34

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", colour=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}"{extra}>{s}</text>')


def line(d, colour=INK, width=1, dash=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{dash}/>')


def marker(kind, x, y, colour):
    if kind == "circle":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{colour}"/>')
    elif kind == "square":
        out.append(f'<rect x="{x - 3:.1f}" y="{y - 3:.1f}" width="6" height="6" fill="{colour}"/>')
    else:
        out.append(f'<path d="M{x:.1f} {y - 4:.1f}l4 7h-8z" fill="{colour}"/>')


def frame(x0, x1, n0, n1, e0, e1, nticks, eticks, ylabel, magic):
    def px(n): return x0 + (n - n0) / (n1 - n0) * (x1 - x0)
    def py(e): return Y0 - (e - e0) / (e1 - e0) * (Y0 - Y1)
    line(f"M{x0} {Y1}V{Y0}H{x1}")
    line("".join(f"M{px(n):.1f} {Y0}v4" for n in nticks) + "".join(f"M{x0} {py(e):.1f}h-4" for e in eticks))
    for n in nticks:
        text(px(n), Y0 + 17, str(n))
    for e in eticks:
        text(x0 - 7, py(e) + 4, str(e), "end")
    text((x0 + x1) / 2, Y0 + 38, "neutron number N")
    text(0, 0, ylabel, extra=f' transform="translate({x0 - 32} {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
    for n in magic:
        line(f"M{px(n):.1f} {Y1 - 6}V{Y0}", INK, 1, "5 4")
        text(px(n), Y1 - 12, str(n), extra=' font-weight="bold"')
    return px, py


px, py = frame(48, 440, 14, 136, 0, 35, range(20, 140, 20), range(0, 36, 10), "S₂ₙ, MeV", (20, 28, 82, 126))
for name, col, kind, n0, vals in S2N:
    line("M" + "L".join(f"{px(n0 + 2 * i):.1f} {py(v):.1f}" for i, v in enumerate(vals)), col, 1.2)
    for i, v in enumerate(vals):
        marker(kind, px(n0 + 2 * i), py(v), col)
text(px(30), py(29), "calcium, Z = 20", "start", GREEN)
text(px(56), py(24.5), "tin, Z = 50", "start", BLUE)
text(px(96), py(22), "lead, Z = 82", "start", RED)

px, py = frame(510, 705, 110, 136, 4, 10, range(110, 140, 5), range(4, 11, 2), "energy released, MeV", (126,))
line("M" + "L".join(f"{px(112 + 2 * i):.1f} {py(v):.1f}" for i, v in enumerate(Q_ALPHA)), INK, 1.2)
for i, v in enumerate(Q_ALPHA):
    marker("circle", px(112 + 2 * i), py(v), INK)
text(px(111), py(8.4), "alpha decay of", "start")
text(px(111), py(8.4) + 15, "polonium", "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

"""Weights of SU(3): the quark triplet, the antiquark triplet and the nine quark-antiquark states.

Each state is a point (I3, Y): the eigenvalues of the two diagonal generators, isospin
I3 = lambda_3 / 2 and hypercharge Y = lambda_8 / sqrt(3). Left: the triplet 3 (u, d, s) and its
conjugate (opposite weights). Right: the nine sums quark + antiquark, a hexagon plus three states
at the centre, which split into the octet 8 and the singlet 1. The vertical axis is drawn as
(sqrt(3)/2) Y so that the triangles are equilateral.
Used by content/algebra/lie-groups-and-lie-algebras/su3-group.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/su3-quark-weights.py
"""
from fractions import Fraction as F
from math import atan2, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 310
S = 84                      # pixels per unit of I3
CY = 160                    # pixel row of Y = 0
CL, CR = 165, 480           # pixel column of I3 = 0 in the left and right panels

# Diagonal entries of I3 = lambda_3/2 and Y = lambda_8/sqrt(3) on (u, d, s).
QUARKS = {"u": (F(1, 2), F(1, 3)), "d": (F(-1, 2), F(1, 3)), "s": (F(0), F(-2, 3))}
ANTI = {"anti-" + q: (-i3, -y) for q, (i3, y) in QUARKS.items()}
MESON = {("u", "anti-d"): "π⁺", ("d", "anti-u"): "π⁻", ("u", "anti-s"): "K⁺",
         ("d", "anti-s"): "K⁰", ("s", "anti-u"): "K⁻", ("s", "anti-d"): "anti-K⁰"}


def frac(v):
    """A weight component as text, e.g. −⅔."""
    names = {F(1, 2): "½", F(1, 3): "⅓", F(2, 3): "⅔", F(0): "0"}
    return ("−" if v < 0 else "") + names[abs(v)]


def pos(cx, i3, y):
    return round(cx + float(i3) * S), round(CY - float(y) * S * sqrt(3) / 2)


def axes(cx, half, top):
    x0, x1 = cx - half, cx + half
    return (f'<path d="M{x0} {CY}H{x1}M{cx} {CY + top}V{CY - top}" fill="none" stroke="{INK}" '
            f'stroke-width="0.8"/>'
            f'<text x="{x1 + 4}" y="{CY + 4}" font-style="italic">I₃</text>'
            f'<text x="{cx - 4}" y="{CY - top - 6}" font-style="italic">Y</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

def tick(cx, i3, y, label, dx, dy):
    """A tick with its value on the I3 axis (y = 0) or on the Y axis (i3 = 0)."""
    x, yy = pos(cx, i3, y)
    mark = f"M{x} {yy - 4}v8" if y == 0 else f"M{x - 4} {yy}h8"
    return (f'<path d="{mark}" stroke="{INK}"/>'
            f'<text x="{x + dx}" y="{yy + dy}" font-size="11" text-anchor="middle">{label}</text>')


# --- Left: 3 and its conjugate ---
out.append(axes(CL, 110, 96))
tri = " ".join("{},{}".format(*pos(CL, *w)) for w in QUARKS.values())
atri = " ".join("{},{}".format(*pos(CL, *w)) for w in ANTI.values())
out.append(f'<polygon points="{tri}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<polygon points="{atri}" fill="none" stroke="{RED}" stroke-width="2" '
           f'stroke-dasharray="6 4"/>')
OFF = {"u": (10, -8), "d": (-76, -8), "s": (10, 16),
       "anti-u": (-50, 16), "anti-d": (10, 16), "anti-s": (10, -8)}
for name, w in QUARKS.items():
    x, y = pos(CL, *w)
    out.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{BLUE}"/>')
    out.append(f'<text x="{x + OFF[name][0]}" y="{y + OFF[name][1]}" fill="{BLUE}">{name} ({frac(w[0])}, {frac(w[1])})</text>')
for name, w in ANTI.items():
    x, y = pos(CL, *w)
    out.append(f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="#fff" stroke="{RED}" '
               f'stroke-width="2"/>')
    out.append(f'<text x="{x + OFF[name][0]}" y="{y + OFF[name][1]}" fill="{RED}">{name}</text>')
out.append(f'<text x="{CL}" y="{H - 28}" text-anchor="middle">quarks (circles) and antiquarks (squares)</text>')
out.append(f'<text x="{CL}" y="{H - 10}" text-anchor="middle">3 and its conjugate</text>')

# --- Right: the nine weights of 3 x conjugate 3 ---
out.append(axes(CR, 120, 96))
out.append(tick(CR, 1, 0, "1", 0, 18) + tick(CR, -1, 0, "−1", 0, 18)
           + tick(CR, 0, 1, "1", -12, -6) + tick(CR, 0, -1, "−1", -14, 16))
sums = {}
for q, (i3, y) in QUARKS.items():
    for a, (j3, z) in ANTI.items():
        sums.setdefault((i3 + j3, y + z), []).append((q, a))
ring = [w for w in sums if w != (0, 0)]
order = sorted(ring, key=lambda w: atan2(float(w[1]), float(w[0])))
hexagon = " ".join("{},{}".format(*pos(CR, *w)) for w in order)
out.append(f'<polygon points="{hexagon}" fill="none" stroke="{GREEN}" stroke-width="2"/>')
LOFF = {"π⁺": (10, -8), "π⁻": (-26, -8), "K⁺": (10, -6), "K⁰": (-24, -6), "K⁻": (-24, 18),
        "anti-K⁰": (10, 18)}
for w, pairs in sums.items():
    x, y = pos(CR, *w)
    if len(pairs) == 1:
        lab = MESON[pairs[0]]
        out.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{GREEN}"/>')
        out.append(f'<text x="{x + LOFF[lab][0]}" y="{y + LOFF[lab][1]}">{lab}</text>')
    else:  # the three neutral states: one dot and two rings
        out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{GREEN}"/>')
        for r in (8, 12)[:len(pairs) - 1]:
            out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{GREEN}" '
                       f'stroke-width="2"/>')
        out.append(f'<text x="{x + 16}" y="{y + 18}">{len(pairs)} states</text>')
n_total = sum(len(p) for p in sums.values())
out.append(f'<text x="{CR}" y="{H - 28}" text-anchor="middle">quark + antiquark: '
           f'{n_total} states = 8 + 1</text>')
out.append(f'<text x="{CR}" y="{H - 10}" text-anchor="middle">pseudoscalar mesons at the '
           f'{len(ring)} corners</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

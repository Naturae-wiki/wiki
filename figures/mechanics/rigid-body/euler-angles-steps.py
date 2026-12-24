"""The three successive rotations that define the Euler angles (z-x-z convention).

Used by content/mechanics/rigid-body/euler-angles.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/euler-angles-steps.py
"""
from math import atan2, cos, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s, sub=""):
    """Italic symbol, with an optional upright subscript."""
    low = f'<tspan font-size="9" dy="3">{sub}</tspan><tspan dy="-3">\u200b</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, w=1.5, dash="", fill="none"):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{style}/>'


def arrow(a, b, color=INK, w=2, dash="", head=9):
    """Arrow from pixel a to pixel b, with a filled head."""
    t = atan2(b[1] - a[1], b[0] - a[0])
    h = min(head, 0.6 * hypot(b[0] - a[0], b[1] - a[1]))
    base = (b[0] - h * cos(t), b[1] - h * sin(t))
    s = 0.42 * h
    tri = (b, (base[0] - s * sin(t), base[1] + s * cos(t)), (base[0] + s * sin(t), base[1] - s * cos(t)))
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in tri)
    return line([a, base], color, w, dash) + f'<polygon points="{pts}" fill="{color}"/>'


def curve_arrow(pts, color=INK, w=1.5, dash=""):
    """Curve through pixel points, with a head on its last stretch."""
    return line(pts[:-1], color, w, dash) + arrow(pts[-2], pts[-1], color, w, head=1e-6) + arrow(
        pts[-4], pts[-1], color, 0.1, head=8)


def save(out, w, h):
    top = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([top, *out, "</svg>"]) + "\n", encoding="utf-8")


W, H = 660, 285
PHI, THETA, PSI = radians(50), radians(38), radians(50)
AZ, EL = radians(-62 + 90), radians(24)     # direction of view
S = 84


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def Rz(a):
    return [[cos(a), sin(a), 0], [-sin(a), cos(a), 0], [0, 0, 1]]


def Rx(a):
    return [[1, 0, 0], [0, cos(a), sin(a)], [0, -sin(a), cos(a)]]


def proj(v, cx, cy):
    """Orthographic view from azimuth AZ and elevation EL."""
    x, y, z = v
    right = -x * sin(AZ) + y * cos(AZ)
    up = -(x * cos(AZ) + y * sin(AZ)) * sin(EL) + z * cos(EL)
    return cx + S * right, cy - S * up


# Rows of each matrix are the three axes, written in fixed-frame components.
A0 = Rz(0)
A1 = Rz(PHI)
A2 = matmul(Rx(THETA), A1)
A3 = matmul(Rz(PSI), A2)
N = f'{it("N")}'
STEPS = [
    ("1. turn by φ about z", A0, A1, 2, "φ", ["x", "y", "z"], ["N", "y′", None]),
    ("2. turn by θ about N", A1, A2, 0, "θ", ["N", "y′", "z"], [None, "y″", "x₃"]),
    ("3. turn by ψ about x₃", A2, A3, 2, "ψ", ["N", "y″", "x₃"], ["x₁", "x₂", None]),
]
OFF = {"x": (-6, 14), "y": (4, 12), "z": (0, -7), "N": (0, 16), "y′": (6, 4), "y″": (6, 4), "x₃": (-6, -6),
       "x₁": (4, 14), "x₂": (-7, -5)}
out = []
for k, (title, old, new, ax, name, lo, ln) in enumerate(STEPS):
    cx, cy = 100 + 222 * k, 170
    o = proj((0, 0, 0), cx, cy)
    out.append(text(cx + 8, 20, title, anchor="middle"))
    for i in range(3):
        if i == ax:
            continue
        # sector swept by this axis
        j = (ax + 1) % 3 if i == (ax + 1) % 3 else (ax + 2) % 3
        ang = {"φ": PHI, "θ": THETA, "ψ": PSI}[name]
        o1, o2 = old[i], old[3 - i - ax]
        sgn = 1 if (ax + 1) % 3 == i else -1
        arc = [proj([0.62 * (cos(ang * t / 10) * o1[m] + sgn * sin(ang * t / 10) * o2[m]) for m in range(3)], cx, cy)
               for t in range(11)]
        out.append(line([o, *arc, o], "none", 0, fill="#ece3d2"))
        out.append(curve_arrow(arc, OCHRE, 1.8))
        mid = proj([0.8 * (cos(ang / 2) * o1[m] + sgn * sin(ang / 2) * o2[m]) for m in range(3)], cx, cy)
        out.append(text(mid[0], mid[1] + 4, it(name), OCHRE, "middle"))
        p = proj(old[i], cx, cy)
        out.append(arrow(o, p, INK, 1.2, "4 3", 7))
        out.append(text(p[0] + OFF[lo[i]][0], p[1] + OFF[lo[i]][1], it(lo[i]), INK, "middle"))
    for i in range(3):
        if i == ax:
            continue
        p = proj(new[i], cx, cy)
        out.append(arrow(o, p, BLUE, 2.2))
        out.append(text(p[0] + OFF[ln[i]][0], p[1] + OFF[ln[i]][1], it(ln[i]), BLUE, "middle"))
    p = proj([1.15 * c for c in new[ax]], cx, cy)
    out.append(arrow(o, p, RED, 3))
    out.append(text(p[0] + OFF[lo[ax]][0], p[1] + OFF[lo[ax]][1], it(lo[ax]), RED, "middle"))
out.append(arrow((70, 270), (100, 270), RED, 3))
out.append(text(108, 274, "axis of the turn"))
out.append(arrow((250, 270), (280, 270), INK, 1.2, "4 3", 7))
out.append(text(288, 274, "before the turn"))
out.append(arrow((430, 270), (460, 270), BLUE, 2.2))
out.append(text(468, 274, "after the turn"))
save(out, W, H)

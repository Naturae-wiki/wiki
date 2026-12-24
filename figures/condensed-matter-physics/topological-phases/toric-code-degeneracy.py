"""Toric code: the operators on the lattice, and the splitting of the ground states in a field.

Left: spins on the edges of a square lattice, a star, a plaquette and two non-contractible loops.
Right: spread of the four lowest energies on an L x L torus in a field h along z. In the sector
without plaquette excitations the model is a transverse-field Ising model on the vertices, with
periodic or antiperiodic boundaries for the four topological sectors, solved here exactly.
Used by content/condensed-matter-physics/topological-phases/topological-order.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/topological-phases/toric-code-degeneracy.py
"""
from math import log10
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def lowest(L, h, sx, sy):
    """Lowest energy / J in the sector with boundary signs sx, sy (constant -L^2 dropped)."""
    n, idx = L * L, np.arange(1 << L * L)
    s = [1 - 2 * ((idx >> k) & 1) for k in range(n)]
    d = np.zeros(1 << n)
    for x in range(L):
        for y in range(L):
            d -= h * s[x + L * y] * s[(x + 1) % L + L * y] * (sx if x == L - 1 else 1)
            d -= h * s[x + L * y] * s[x + L * ((y + 1) % L)] * (sy if y == L - 1 else 1)

    def apply(v):
        v = v.ravel()
        t, w = v.reshape((2,) * n), d * v
        for k in range(n):
            w = w - np.flip(t, k).ravel()
        return w
    op = LinearOperator((1 << n, 1 << n), matvec=apply, dtype=float)
    return eigsh(op, k=1, which="SA", tol=1e-13, v0=np.ones(1 << n))[0][0]


def spread(L, h):
    e = [lowest(L, h, a, b) for a in (1, -1) for b in (1, -1)]
    return max(e) - min(e)


o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" width="700" height="330" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# --- Left: lattice, 5 x 5 cells, opposite sides identified ---
S, X, Y = 48, 34, 40
gx, gy = (lambda i: X + S * i), (lambda j: Y + S * j)
o.append(f'<path d="{"".join(f"M{gx(i)} {gy(0)}V{gy(5)}M{gx(0)} {gy(i)}H{gx(5)}" for i in range(6))}" '
         f'stroke="{INK}" stroke-width="0.7" stroke-opacity="0.5" fill="none"/>')
o.append(f'<rect x="{gx(3)}" y="{gy(3)}" width="{S}" height="{S}" fill="{BLUE}" fill-opacity="0.2" '
         f'stroke="{BLUE}" stroke-width="3"/>')
o.append(f'<path d="M{gx(1)} {gy(0) + 24}V{gy(2) - 24}M{gx(1) - 24} {gy(1)}h48" stroke="{RED}" stroke-width="4"/>')
o.append(f'<path d="M{gx(0)} {gy(2)}H{gx(5)}" stroke="{BLUE}" stroke-width="3"/>')
o.append(f'<path d="M{gx(4) + 24} {gy(0)}V{gy(5)}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="7 4"/>')
o += [f'<circle cx="{gx(i) + 24}" cy="{gy(j)}" r="2.6"/><circle cx="{gx(i)}" cy="{gy(j) + 24}" r="2.6"/>'
      for i in range(5) for j in range(5)]


def tag(x, y, s, w, c):
    o.append(f'<rect x="{x - w / 2}" y="{y - 11}" width="{w}" height="15" fill="white" fill-opacity="0.9"/>'
             f'<text x="{x}" y="{y}" fill="{c}" text-anchor="middle">{s}</text>')


tag(gx(1) + 48, gy(1) - 9, "star A (X)", 66, RED)
tag(gx(3) + 24, gy(3) + 28, "B (Z)", 36, BLUE)
tag(gx(2) + 24, gy(2) - 9, "loop of Z", 60, BLUE)
tag(gx(3) + 34, gy(4) + 42, "loop of X", 60, RED)
o.append(f'<text x="{gx(0) + 120}" y="22" text-anchor="middle">spins (dots) on the edges of a torus</text>')
o.append(f'<text x="{gx(0) + 120}" y="{gy(5) + 22}" text-anchor="middle">opposite sides are identified</text>')

# --- Right: splitting against field, log-log ---
XA, XB, YA, YB = 390, 630, 40, 280
px = lambda h: XA + (log10(h) - log10(0.04)) / (log10(0.32) - log10(0.04)) * (XB - XA)
py = lambda e: YB - (log10(e) + 5) / 5 * (YB - YA)
o.append(f'<path d="M{XA} {YA}V{YB}H{XB}' + "".join(f"M{XA} {py(10.0 ** -k):.1f}h-4" for k in range(6))
         + "".join(f"M{px(h):.1f} {YB}v4" for h in (0.05, 0.1, 0.2, 0.3)) + f'" fill="none" stroke="{INK}"/>')
sup = dict(zip("012345", "⁰¹²³⁴⁵"))
o += [f'<text x="{XA - 8}" y="{py(10.0 ** -k) + 4:.1f}" text-anchor="end">'
      f'{"1" if k == 0 else "10⁻" + sup[str(k)]}</text>' for k in range(6)]
o += [f'<text x="{px(h):.1f}" y="{YB + 18}" text-anchor="middle">{h}</text>' for h in (0.05, 0.1, 0.2, 0.3)]
for L, c, dash, kind in ((2, GREEN, "2 4", "t"), (3, BLUE, "7 4", "s"), (4, RED, "", "c")):
    p = [(px(h), py(spread(L, h))) for h in (0.05, 0.07, 0.1, 0.14, 0.2, 0.3)]
    o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="none" stroke="{c}" '
             f'stroke-width="2"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    for x, y in p:
        o.append({"t": f'<path d="M{x:.1f} {y - 6:.1f}l5.5 10h-11z" fill="{c}"/>',
                  "s": f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{c}"/>',
                  "c": f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{c}"/>'}[kind])
    o.append(f'<text x="{p[-1][0] + 12:.1f}" y="{p[-1][1] + {2: -2, 3: 5, 4: 14}[L]:.1f}" fill="{c}">L = {L}</text>')
o.append(f'<text x="{(XA + XB) / 2}" y="{YB + 38}" text-anchor="middle">field h / J</text>')
o.append(f'<text x="{(XA + XB) / 2 + 10}" y="22" text-anchor="middle">spread of the four lowest energies / J</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

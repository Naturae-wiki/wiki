"""Anyons: two of them in a harmonic trap, and the exchange phase of two Laughlin quasiholes.

Left: exact energies 2n + 1 + |l - theta/pi| (l even) of the relative motion, in units of hbar omega.
Right: exchange phase from the Berry phase, theta/pi = 2 k1 - k2, by Monte Carlo sampling of
40 electrons for q = 3 and for a full level, q = 1. The points drawn
are stored results of 3 million sweeps each; --sample repeats them with 20000 sweeps, in about
ten minutes and with errors of a few hundredths.
Used by content/condensed-matter-physics/topological-phases/anyons.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/topological-phases/anyon-spectrum-and-exchange.py
     add --sample to repeat a short sampling and print it beside the stored values
"""
import sys
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
# half separation in magnetic lengths -> (theta/pi, statistical error)
STORED = {3: {1: (0.2515, 0.0008), 2: (0.3713, 0.0019), 3: (0.3239, 0.0029), 4: (0.3402, 0.0035),
              5: (0.3341, 0.0047), 6: (0.3307, 0.0062), 7: (0.3281, 0.0067)},
          1: {1: (0.6869, 0.0016), 2: (0.9977, 0.0032), 3: (0.9875, 0.0053), 4: (0.9972, 0.0061),
              5: (1.0064, 0.0093)}}


def mean_power(q, eta, holes, n=40, sweeps=20000, seed=1):
    """Mean power of eta in the normalized wave function with 1 hole at eta or 2 at +-eta."""
    import numpy as np
    rng = np.random.default_rng(seed)
    z = np.sqrt(2 * q * n * rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
    hole = (lambda a: abs(a - eta) ** 2) if holes == 1 else (lambda a: abs(a * a - eta * eta) ** 2)
    total = 0.0
    for t in range(-sweeps // 10, sweeps):
        for i in range(n):
            a = z[i] + 0.75 * q ** 0.5 * complex(*rng.normal(size=2))
            other = np.delete(z, i)
            d = q * np.sum(np.log(abs(a - other) ** 2 / abs(z[i] - other) ** 2))
            d += np.log(hole(a) / hole(z[i])) - (abs(a) ** 2 - abs(z[i]) ** 2) / 2
            if np.log(rng.random()) < d:
                z[i] = a
        if t >= 0:
            total += np.sum(eta / (eta - z) if holes == 1 else 2 * eta ** 2 / (eta ** 2 - z ** 2)).real
    return total / sweeps


if "--sample" in sys.argv:
    for q in STORED:
        for eta, (value, _) in STORED[q].items():
            print(q, eta, value, round(2 * mean_power(q, eta, 1) - mean_power(q, eta, 2, seed=2), 3))

o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" width="700" height="330" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
YA, YB = 40, 270
# --- Left ---
XA, XB = 50, 290
px, py = (lambda a: XA + a * (XB - XA)), (lambda e: YB - (e - 0.5) / 4 * (YB - YA))
o.append(f'<path d="M{XA} {YA}V{YB}H{XB}V{YA}' + "".join(f"M{XA} {py(k):.1f}h-4" for k in (1, 2, 3, 4))
         + "".join(f"M{px(a):.1f} {YB}v4" for a in (0, 1 / 3, 0.5, 1)) + f'" fill="none" stroke="{INK}"/>')
for n in range(3):
    for l in range(-4, 7, 2):
        a, b = 2 * n + 1 + abs(l), 2 * n + 1 + abs(l - 1)
        if max(a, b) <= 4.5:
            up = b > a
            o.append(f'<path d="M{px(0)} {py(a):.1f}L{px(1)} {py(b):.1f}" stroke="{RED if up else BLUE}" '
                     f'stroke-width="2"' + ("" if up else ' stroke-dasharray="7 4"') + "/>")
o.append(f'<path d="M{px(1 / 3):.1f} {YB}V{py(4 / 3):.1f}" stroke="{GREEN}" stroke-dasharray="2 3"/>'
         f'<circle cx="{px(1 / 3):.1f}" cy="{py(4 / 3):.1f}" r="5" fill="{GREEN}"/>'
         f'<text x="{px(1 / 3) + 10:.1f}" y="{py(4 / 3) + 14:.1f}" fill="{GREEN}">4/3 at θ = π/3</text>')
o += [f'<text x="{XA - 8}" y="{py(k) + 4:.1f}" text-anchor="end">{k}</text>' for k in (1, 2, 3, 4)]
o += [f'<text x="{px(a):.1f}" y="{YB + 18}" text-anchor="middle">{s}</text>'
      for a, s in ((0, "0"), (1 / 3, "1/3"), (0.5, "1/2"), (1, "1"))]
o.append(f'<text x="{px(0)}" y="{YB + 34}" text-anchor="middle">bosons</text>'
         f'<text x="{px(1)}" y="{YB + 34}" text-anchor="middle">fermions</text>'
         f'<text x="{px(0.5)}" y="{YB + 50}" text-anchor="middle">θ / π</text>'
         f'<text x="{px(0.5)}" y="22" text-anchor="middle">relative energy of two anyons in a trap / ħω</text>')
# --- Right ---
XA, XB = 400, 670
qx, qy = (lambda d: XA + d / 15 * (XB - XA)), (lambda t: YB - t / 1.15 * (YB - YA))
o.append(f'<path d="M{XA} {YA}V{YB}H{XB}' + "".join(f"M{XA} {qy(t):.1f}h-4" for t in (0, 1 / 3, 2 / 3, 1))
         + "".join(f"M{qx(d):.1f} {YB}v4" for d in range(0, 15, 2)) + f'" fill="none" stroke="{INK}"/>')
o.append(f'<path d="M{XA} {qy(1):.1f}H{XB}M{XA} {qy(1 / 3):.1f}H{XB}" stroke="{INK}" stroke-width="0.8" '
         'stroke-dasharray="3 3"/>')
o += [f'<text x="{XA - 8}" y="{qy(t) + 4:.1f}" text-anchor="end">{s}</text>'
      for t, s in ((0, "0"), (1 / 3, "1/3"), (2 / 3, "2/3"), (1, "1"))]
o += [f'<text x="{qx(d):.1f}" y="{YB + 18}" text-anchor="middle">{d}</text>' for d in range(0, 15, 2)]
for q, c in ((3, RED), (1, BLUE)):
    for eta, (t, _) in STORED[q].items():
        x, y = qx(2 * eta), qy(t)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{c}"/>' if q == 3 else
                 f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{c}"/>')
o.append(f'<text x="{qx(6)}" y="{qy(0.41):.1f}" fill="{RED}">filling 1/3 (circles)</text>'
         f'<text x="{qx(4.5)}" y="{qy(0.88):.1f}" fill="{BLUE}">full level (squares)</text>'
         f'<text x="{(XA + XB) / 2}" y="{YB + 38}" text-anchor="middle">distance between the holes / magnetic length</text>'
         f'<text x="{(XA + XB) / 2}" y="22" text-anchor="middle">exchange phase of two quasiholes, |θ| / π</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

"""The lattice of gauge theory, and the mean plaquette of pure SU(3) from a small simulation.

Left: a plane of the lattice, with quarks on the sites, a gluon matrix U on each link and the
smallest closed loop, the plaquette. Right: mean of (1/3) Re Tr P, for the Wilson action on a 6^4
periodic lattice, against beta = 6/g^2: points from the Metropolis method (function simulate
below, 100 measurements after 50 sweeps of warm-up), solid line the strong-coupling series
beta/18 + beta^2/216, dashed line the weak-coupling law 1 - 2/beta.
Used by content/quantum-field-theory/quantum-chromodynamics/lattice-qcd.md.

Writes a small hand-built SVG next to this script. The points are stored in DATA; to compute them
again (several minutes, needs numpy) add the option --simulate.
Run: python figures/quantum-field-theory/quantum-chromodynamics/lattice-and-plaquette.py
"""
import sys
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 310
# beta: mean plaquette. Statistical errors are below 0.003, smaller than the markers.
DATA = {0.5: 0.0294, 1: 0.0596, 2: 0.1290, 3: 0.2057, 4: 0.2904, 5: 0.4003, 5.5: 0.5050, 6: 0.5950,
        7: 0.6729, 8: 0.7217, 9: 0.7567, 10: 0.7840}


def simulate(beta, L=6, sweeps=150, skip=50, hits=8, seed=1):
    """Mean plaquette (1/3) Re Tr P of pure SU(3) lattice gauge theory by the Metropolis method."""
    rng = np.random.default_rng(seed)
    U = np.broadcast_to(np.eye(3, dtype=complex), (4, L, L, L, L, 3, 3)).copy()
    parity = np.indices((L,) * 4).sum(0) % 2
    dag = lambda m: np.conj(np.swapaxes(m, -1, -2))
    up = lambda m, d: np.roll(m, -1, d)
    down = lambda m, d: np.roll(m, 1, d)
    eps, out = 0.4, []
    for sweep in range(sweeps):
        for mu in range(4):
            for par in (0, 1):
                staple = 0
                for nu in range(4):
                    if nu != mu:
                        staple = staple + up(U[nu], mu) @ dag(up(U[mu], nu)) @ dag(U[nu])
                        staple = staple + down(dag(up(U[nu], mu)) @ dag(U[mu]) @ U[nu], nu)
                mask = parity == par
                link, st = U[mu][mask], staple[mask]
                for _ in range(hits):
                    h = rng.normal(size=link.shape) + 1j * rng.normal(size=link.shape)
                    h = eps * (h + dag(h)) / 2
                    h = h - np.trace(h, axis1=1, axis2=2)[:, None, None] * np.eye(3) / 3
                    w, v = np.linalg.eigh(h)
                    new = (v * np.exp(1j * w)[:, None, :]) @ dag(v) @ link
                    gain = beta / 3 * np.einsum("nij,nji->n", new - link, st).real
                    ok = rng.random(len(link)) < np.exp(np.minimum(gain, 0))
                    link[ok] = new[ok]
                    # step size kept near 50% acceptance, and bounded so that det U stays 1
                    eps = min(1.5, eps * (1.02 if ok.mean() > 0.5 else 0.98))
                U[mu][mask] = link
        if sweep >= skip:
            p = [np.einsum("...ij,...ji->...", U[m] @ up(U[n], m), dag(U[n] @ up(U[m], n))).real.mean() / 3
                 for m in range(4) for n in range(m)]
            out.append(np.mean(p))
    out = np.array(out)
    blocks = out.reshape(10, -1).mean(1)          # ten blocks, to estimate the error
    return out.mean(), blocks.std(ddof=1) / 10 ** 0.5


if "--simulate" in sys.argv:
    for b in DATA:
        DATA[b], err = simulate(b)
        print(f"{b:5} {DATA[b]:.4f} +- {err:.4f}")

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# --- Left: sites, links, plaquette ---
A, X, Y = 62, 38, 62
grid = "".join(f"M{X + i * A} {Y - 14}V{Y + 3 * A + 14}M{X - 14} {Y + i * A}H{X + 3 * A + 14}" for i in range(4))
o.append(f'<path d="{grid}" stroke="{INK}" stroke-width="1"/>')
x0, y0 = X + A, Y + A
o.append(f'<rect x="{x0}" y="{y0}" width="{A}" height="{A}" fill="{BLUE}" fill-opacity=".12" stroke="{BLUE}" stroke-width="3"/>')
m = A / 2
for x, y, d in ((x0 + m + 6, y0 + A, "l-10 -5v10z"), (x0 + A, y0 + m - 6, "l-5 10h10z"),
                (x0 + m - 6, y0, "l10 -5v10z"), (x0, y0 + m + 6, "l-5 -10h10z")):
    o.append(f'<path d="M{x} {y}{d}" fill="{BLUE}"/>')
o.append(f'<path d="M{X} {Y + 3 * A}h{A}" stroke="{RED}" stroke-width="4"/><path d="M{X + m + 8} {Y + 3 * A}l-13 -6v12z" fill="{RED}"/>')
for i in range(4):
    for j in range(4):
        o.append(f'<circle cx="{X + i * A}" cy="{Y + j * A}" r="5" fill="{INK}"/>')
o.append(f'<text x="{x0 + m}" y="{y0 + m + 5}" text-anchor="middle" font-size="14" fill="{BLUE}">P</text>')
o.append(f'<text x="{X + m}" y="{Y + 3 * A - 11}" text-anchor="middle" fill="{RED}">U</text>')
o.append(f'<path d="M{X + 2 * A + 6} {Y + 3 * A + 24}h{A - 12}m-6 -4l6 4l-6 4M{X + 2 * A + 12} {Y + 3 * A + 20}l-6 4l6 4" stroke="{INK}" fill="none"/>')
o.append(f'<text x="{X + 2.5 * A}" y="{Y + 3 * A + 40}" text-anchor="middle">a</text>')
o.append(f'<text x="{X + 1.5 * A}" y="20" text-anchor="middle">quarks on sites (dots),</text>')
o.append(f'<text x="{X + 1.5 * A}" y="36" text-anchor="middle">gluon matrices U on links</text>')

# --- Right: mean plaquette ---
X0, X1, Y0, Y1 = 350, 660, 255, 30


def px(b):
    return X0 + b / 10.5 * (X1 - X0)


def py(p):
    return Y0 - p / 0.9 * (Y0 - Y1)


ticks = "".join(f"M{px(b):.1f} {Y0}v4" for b in range(0, 11, 2)) + "".join(f"M{X0} {py(p / 10):.1f}h-4" for p in range(0, 9, 2))
o.append(f'<path d="M{X0} {Y1 - 6}V{Y0}H{X1}{ticks}" stroke="{INK}" fill="none"/>')
strong = " ".join(f"{px(b / 4):.1f},{py(b / 72 + b * b / 3456):.1f}" for b in range(0, 28))
weak = " ".join(f"{px(b / 4):.1f},{py(1 - 8 / b):.1f}" for b in range(12, 43))
o.append(f'<polyline points="{strong}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
o.append(f'<polyline points="{weak}" fill="none" stroke="{GREEN}" stroke-width="2" stroke-dasharray="7 4"/>')
for b, p in DATA.items():
    o.append(f'<circle cx="{px(b):.1f}" cy="{py(p):.1f}" r="4" fill="{RED}"/>')
for b in range(0, 11, 2):
    o.append(f'<text x="{px(b):.1f}" y="{Y0 + 18}" text-anchor="middle">{b}</text>')
for p in range(0, 9, 2):
    o.append(f'<text x="{X0 - 8}" y="{py(p / 10) + 4:.1f}" text-anchor="end">{p / 10:g}</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="295" text-anchor="middle">β = 6/g²</text>')
o.append(f'<text transform="translate(304 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">mean plaquette</text>')
o.append(f'<circle cx="{X0 + 18}" cy="34" r="4" fill="{RED}"/><text x="{X0 + 30}" y="38">simulation, 6⁴ sites</text>')
o.append(f'<text x="{px(6.3):.0f}" y="{py(.33):.0f}" fill="{BLUE}">strong coupling:</text><text x="{px(6.3):.0f}" y="{py(.33) + 15:.0f}" fill="{BLUE}">β/18 + β²/216</text>')
o.append(f'<text x="{px(3.6):.0f}" y="{py(.56):.0f}" fill="{GREEN}" text-anchor="end">weak coupling:</text><text x="{px(3.6):.0f}" y="{py(.56) + 15:.0f}" fill="{GREEN}" text-anchor="end">1 − 2/β</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

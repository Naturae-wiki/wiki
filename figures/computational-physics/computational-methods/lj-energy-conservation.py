"""A small molecular-dynamics run: 108 Lennard-Jones atoms with velocity Verlet.

Reduced units (sigma = epsilon = m = k_B = 1). The atoms start on a face-centred cubic
lattice at density 0.8 in a periodic cubic box, with random velocities scaled to T = 1.5
and zero total momentum. The pair potential is cut at 2.5 sigma and shifted to zero there,
so the total energy is a conserved quantity. The run uses the minimum-image convention.

The figure shows, per atom, the kinetic, potential and total energy for time step 0.005,
and the total energy for time step 0.02 offset for comparison: kinetic and potential
energy trade large amounts while the total stays flat, and its fluctuation grows
quickly with the time step. Summary numbers are printed for the page.
Used by content/computational-physics/computational-methods/molecular-dynamics.md.

Writes a small hand-built SVG (no matplotlib; numpy for the arithmetic) next to this script.
Run: python figures/computational-physics/computational-methods/lj-energy-conservation.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
RHO, T0, RC, CELLS = 0.8, 1.5, 2.5, 3
N = 4 * CELLS ** 3
BOX = (N / RHO) ** (1 / 3)
VSHIFT = 4 * (RC ** -12 - RC ** -6)


def lattice():
    a = BOX / CELLS
    basis = np.array([[0, 0, 0], [0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5]])
    cells = np.array([[i, j, k] for i in range(CELLS) for j in range(CELLS) for k in range(CELLS)])
    return ((cells[:, None, :] + basis[None, :, :]).reshape(-1, 3) + 0.25) * a


def forces(x):
    d = x[:, None, :] - x[None, :, :]
    d -= BOX * np.round(d / BOX)                 # minimum image
    r2 = (d ** 2).sum(-1)
    np.fill_diagonal(r2, np.inf)
    inside = r2 < RC * RC
    inv6 = np.where(inside, r2 ** -3, 0.0)
    pot = 0.5 * np.sum(np.where(inside, 4 * (inv6 ** 2 - inv6) - VSHIFT, 0.0))
    fmag = np.where(inside, 24 * (2 * inv6 ** 2 - inv6) / r2, 0.0)
    return (fmag[:, :, None] * d).sum(1), pot


def run(dt, t_end=10.0):
    rng = np.random.default_rng(7)
    x = lattice()
    v = rng.normal(size=(N, 3))
    v -= v.mean(0)
    v *= np.sqrt(3 * (N - 1) * T0 / (v ** 2).sum())
    f, u = forces(x)
    out = []
    for step in range(int(round(t_end / dt)) + 1):
        if step % max(1, int(round(0.02 / dt))) == 0:
            k = 0.5 * (v ** 2).sum()
            out.append((step * dt, k / N, u / N, (k + u) / N))
        v += 0.5 * dt * f
        x += dt * v
        f, u = forces(x)
        v += 0.5 * dt * f
    return np.array(out)


a = run(0.005)
b = run(0.02)
for name, s in (("dt=0.005", a), ("dt=0.02", b)):
    e = s[:, 3]
    print(f"{name}: E/N mean {e.mean():.4f}, std {e.std():.2e}, "
          f"K/N {s[:, 1].min():.3f}..{s[:, 1].max():.3f}, U/N {s[:, 2].min():.3f}..{s[:, 2].max():.3f}")
late = a[a[:, 0] > 4]
print(f"late T = {2 * late[:, 1].mean() * N / (3 * (N - 1)):.3f}")

# plot
W, H = 640, 380
L, R, T, B = 70, 470, 25, 320
YMIN, YMAX = -6.0, 3.0
sx = lambda t: L + (R - L) * t / 10.0
sy = lambda y: B - (B - T) * (y - YMIN) / (YMAX - YMIN)
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    svg.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


svg.append(f'<path d="M {L} {T} L {L} {B} L {R} {B}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
for t in range(0, 11, 2):
    svg.append(f'<line x1="{sx(t):.1f}" y1="{B}" x2="{sx(t):.1f}" y2="{B + 5}" stroke="{INK}"/>')
    text(sx(t), B + 19, str(t))
for y in range(-6, 4, 2):
    svg.append(f'<line x1="{L - 5}" y1="{sy(y):.1f}" x2="{L}" y2="{sy(y):.1f}" stroke="{INK}"/>')
    text(L - 9, sy(y) + 4, str(y).replace("-", "\u2212"), anchor="end")
text((L + R) / 2, B + 42, "time (units of \u03c3\u221a(m/\u03b5))", size=13)
text(22, (T + B) / 2, "energy per atom (units of \u03b5)", size=13,
     extra=f' transform="rotate(-90 22 {(T + B) / 2})"')

series = [
    (a[:, 0], a[:, 1], RED, "7 4", "kinetic"),
    (a[:, 0], a[:, 2], BLUE, None, "potential"),
    (a[:, 0], a[:, 3], INK, None, "total, \u0394t = 0.005"),
    (b[:, 0], b[:, 3] + 1.5, OCHRE, "2 3", "total, \u0394t = 0.02 (+1.5)"),
]
for k, (t, y, colour, dash, label) in enumerate(series):
    t, y = t[::5], y[::5]
    pts = " ".join(f"{'M' if i == 0 else 'L'} {sx(ti):.1f} {sy(yi):.1f}" for i, (ti, yi) in enumerate(zip(t, y)))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    svg.append(f'<path d="{pts}" fill="none" stroke="{colour}" stroke-width="1.8"{da}/>')
    ly = 60 + 24 * k
    svg.append(f'<line x1="{R + 12}" y1="{ly}" x2="{R + 42}" y2="{ly}" stroke="{colour}" stroke-width="1.8"{da}/>')
    text(R + 48, ly + 4, label, colour, 11, "start")
svg.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")

"""Orientational order in a liquid crystal.

Left: three sketches of rod-like molecules, in the isotropic liquid (random directions and
positions), the nematic phase (directions aligned along the director n, positions random) and
the smectic A phase (aligned and stacked in layers). The rods are placed by a fixed
pseudo-random sequence, so the figure is reproducible.
Right: the nematic order parameter S = <P2(cos theta)> against temperature in Maier-Saupe
mean-field theory, solved self-consistently by the script. S jumps from about 0.43 to zero at
the nematic-isotropic transition temperature T_NI (a first-order transition).
Used by content/condensed-matter-physics/soft-matter/liquid-crystals.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/soft-matter/liquid-crystal-order.py
"""
import random
from math import cos, exp, log, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 300


# ---------- Maier-Saupe theory ----------
def p2(x):
    return 1.5 * x * x - 0.5


def integrate(f, n=400):
    """Simpson's rule on [0, 1]."""
    h = 1.0 / n
    s = f(0.0) + f(1.0)
    s += sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
    return s * h / 3


def mean_p2(a):
    """<P2> for the single-molecule weight exp(a P2(cos theta))."""
    z = integrate(lambda x: exp(a * p2(x)))
    return integrate(lambda x: p2(x) * exp(a * p2(x))) / z


def s_nematic(t):
    """Largest self-consistent S at reduced temperature t = kT/u (0 if none), by iteration."""
    s = 0.9
    for _ in range(400):
        s = mean_p2(s / t)
    return s if s > 1e-3 else 0.0


def free_energy(s, t):
    """Mean-field free energy per molecule in units of u, relative to the isotropic phase."""
    return s * s / 2 - t * log(integrate(lambda x: exp(s / t * p2(x))))


def bisect(f, a, b, n=50):
    for _ in range(n):
        m = (a + b) / 2
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


T_C = bisect(lambda t: free_energy(s_nematic(t), t), 0.215, 0.2215)
S_C = s_nematic(T_C)

# ---------- drawing ----------
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

rng = random.Random(7)
BOX = 112          # side of each sketch, in pixels
TOP = 40
L = 18             # rod length


def rod(x, y, ang, color):
    dx, dy = L / 2 * cos(ang), L / 2 * sin(ang)
    return (f'<line x1="{x - dx:.0f}" y1="{y - dy:.0f}" x2="{x + dx:.0f}" y2="{y + dy:.0f}" '
            f'stroke="{color}"/>')


def sketch(x0, kind):
    parts = [f'<rect x="{x0}" y="{TOP}" width="{BOX}" height="{BOX}" fill="none" stroke="{INK}"/>',
             '<g stroke-width="4" stroke-linecap="round">']
    if kind == "smectic":
        for row in range(4):
            y = TOP + 16 + row * 27
            for col in range(7):
                x = x0 + 12 + col * 15 + rng.uniform(-2, 2)
                parts.append(rod(x, y, pi / 2 + rng.uniform(-0.15, 0.15), GREEN))
        return parts + ["</g>"]
    pts = []
    while len(pts) < 26:
        x, y = x0 + rng.uniform(12, BOX - 12), TOP + rng.uniform(12, BOX - 12)
        if all((x - a) ** 2 + (y - b) ** 2 > 15 ** 2 for a, b in pts):
            pts.append((x, y))
    for x, y in pts:
        if kind == "iso":
            parts.append(rod(x, y, rng.uniform(0, pi), RED))
        else:
            parts.append(rod(x, y, pi / 2 + rng.uniform(-0.25, 0.25), BLUE))
    return parts + ["</g>"]


labels = [("isotropic", "iso", 14), ("nematic", "nem", 136), ("smectic A", "smectic", 258)]
for name, kind, x0 in labels:
    out += sketch(x0, kind)
    out.append(f'<text x="{x0 + BOX // 2}" y="{TOP + BOX + 20}" text-anchor="middle">{name}</text>')
# director arrow next to the nematic box
out.append(f'<path d="M190 {TOP + BOX + 60}V{TOP + BOX + 32}M185 {TOP + BOX + 40}L190 '
           f'{TOP + BOX + 32}L195 {TOP + BOX + 40}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<text x="200" y="{TOP + BOX + 52}" font-style="italic" font-weight="bold">n</text>')
out.append(f'<text x="214" y="{TOP + BOX + 52}">director</text>')
out.append(f'<text x="314" y="{TOP + BOX + 52}" text-anchor="middle">layers</text>')
out.append(f'<text x="70" y="{TOP + BOX + 52}" text-anchor="middle">no order</text>')
out.append(f'<text x="192" y="24" text-anchor="middle">cooling: order increases →</text>')

# right panel: S against T / T_NI
X0, X1, Y0, Y1 = 440, 660, 250, 40
TMIN, TMAX = 0.6, 1.1


def px(r):
    return X0 + (r - TMIN) / (TMAX - TMIN) * (X1 - X0)


def py(s):
    return Y0 - s * (Y0 - Y1)


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
ticks = "".join(f"M{px(r):.0f} {Y0}v4" for r in (0.6, 0.7, 0.8, 0.9, 1.0, 1.1))
ticks += "".join(f"M{X0} {py(s):.0f}h-4" for s in (0, 0.2, 0.4, 0.6, 0.8, 1.0))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
curve = []
r = TMIN
while r < 1.0:
    curve.append(f"{px(r):.0f},{py(s_nematic(r * T_C)):.0f}")
    r += 0.02
curve.append(f"{px(1.0):.0f},{py(S_C):.0f}")
out.append(f'<polyline points="{" ".join(curve)}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
out.append(f'<path d="M{px(1.0):.0f} {py(S_C):.0f}V{py(0):.0f}" stroke="{INK}" '
           f'stroke-dasharray="3 3"/>')
out.append(f'<path d="M{px(1.0):.0f} {py(0) - 1:.0f}H{px(TMAX):.0f}" stroke="{RED}" '
           f'stroke-width="2.5" stroke-dasharray="7 4"/>')
out.append(f'<circle cx="{px(1.0):.0f}" cy="{py(S_C):.0f}" r="4" fill="{BLUE}"/>')
out.append(f'<text x="{px(1.0) - 6:.0f}" y="{py(S_C) - 10:.0f}" text-anchor="end">'
           f'jump to 0 from {S_C:.2f}</text>')
out.append(f'<text x="{px(0.66):.0f}" y="{py(0.85):.0f}" fill="{BLUE}">nematic</text>')
out.append(f'<text x="{px(1.0) + 4:.0f}" y="{py(0.08):.0f}" fill="{RED}">isotropic</text>')
for rr in (0.6, 0.7, 0.8, 0.9, 1.0, 1.1):
    out.append(f'<text x="{px(rr):.0f}" y="{Y0 + 17}" text-anchor="middle">{rr:.1f}</text>')
for s in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
    out.append(f'<text x="{X0 - 7}" y="{py(s) + 4:.0f}" text-anchor="end">{s:.1f}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}" text-anchor="middle">temperature T / T(NI)</text>')
out.append(f'<text transform="translate({X0 - 36} {(Y0 + Y1) // 2}) rotate(-90)" '
           f'text-anchor="middle">order parameter S</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="24" text-anchor="middle">Maier–Saupe theory</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"kT_NI/u = {T_C:.4f}, S at T_NI = {S_C:.3f}")

"""Left: a wave sin(w' D exp(-kappa t/c)) that is periodic for an observer falling through the horizon,
as received far away: the crests arrive at longer and longer intervals. Right: Hawking temperature
against mass, with the cosmic background temperature for comparison.
Used by content/relativity/advanced-topics/hawking-radiation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/advanced-topics/hawking-wave-stretching-and-temperature.py
"""
from math import cos, exp, log, log10, pi
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
G, C, HBAR, KB, MSUN = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23, 1.98841e30
T_CMB = 2.725


def t_hawking(m):
    return HBAR * C ** 3 / (8 * pi * G * m * KB)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: received wave. Phase 2 pi N exp(-s), s = kappa t / c ---
X0, X1 = 30, 300
N, S = 12, 3.6
MID, AMP = 110, 42


def px(s):
    return X0 + s / S * (X1 - X0)


pts, phase = [], 0.0
for i in range(361):                    # points at equal steps of phase where fast, of time where slow
    s = S * i / 360
    pts.append(f"{px(s):.1f},{MID - AMP * cos(2 * pi * N * exp(-s)):.1f}")
out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BLUE}" stroke-width="1.6"/>')
out.append(f'<text x="{X0}" y="24">wave received far away</text>')
crests = [log(N / n) for n in range(1, N + 1)]
out.append(f'<path d="{"".join(f"M{px(s):.1f} 172v14" for s in crests)}" stroke="{RED}" stroke-width="2"/>')
out.append(f'<path d="M{X0} 186H{X1}m-7 -4l7 4l-7 4M{px(0):.0f} 186v5M{px(1):.1f} 186v5M{px(2):.1f} 186v5M{px(3):.1f} 186v5" '
           f'fill="none" stroke="{INK}"/>')
for n in range(4):
    out.append(f'<text x="{px(n):.1f}" y="205" text-anchor="middle">{n}</text>')
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="225" text-anchor="middle">time of arrival t, in units of c/κ</text>')
xs = [X0 + (X1 - X0) * (N - n) / N for n in range(N, 0, -1)]
out.append(f'<path d="{"".join(f"M{x:.1f} 256v14" for x in xs)}" stroke="{RED}" stroke-width="2"/>')
out.append(f'<path d="M{X0} 270H{X1}m-7 -4l7 4l-7 4" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X1} 250v26" stroke="{INK}" stroke-width="2.5" stroke-dasharray="3 2"/>')
out.append(f'<text x="{X0}" y="292">same crests, falling observer\'s time</text>')
out.append(f'<text x="{X1 + 4}" y="310" text-anchor="end">end mark: horizon crossed</text>')

# --- Right: temperature against mass ---
A0, A1, B0, B1 = 400, 640, 268, 40
L0, L1, K0, K1 = 10, 38, -15, 13


def mx(m):
    return A0 + (log10(m) - L0) / (L1 - L0) * (A1 - A0)


def ty(t):
    return B0 - (log10(t) - K0) / (K1 - K0) * (B0 - B1)


m_eq = t_hawking(1.0) / T_CMB
out.append(f'<path d="M{mx(1e10):.1f} {ty(t_hawking(1e10)):.1f}L{mx(1e38):.1f} {ty(t_hawking(1e38)):.1f}" '
           f'stroke="{BLUE}" stroke-width="2.4"/>')
out.append(f'<path d="M{A0} {ty(T_CMB):.1f}H{A1}" stroke="{RED}" stroke-width="1.8" stroke-dasharray="7 4"/>')
out.append(f'<text x="{A1}" y="{ty(T_CMB) - 7:.0f}" text-anchor="end" fill="{RED}">background, 2.7 K</text>')
for m, label, dx, dy, anchor in ((4e11, "4×10¹¹ kg", 10, 0, "start"), (m_eq, "4.5×10²² kg", -8, 20, "end"),
                                 (MSUN, "Sun's mass", -9, 14, "end"), (4.3e6 * MSUN, "galactic centre", -10, 4, "end")):
    x, y = mx(m), ty(t_hawking(m))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{INK}"/>'
               f'<text x="{x + dx:.0f}" y="{y + dy:.0f}" text-anchor="{anchor}">{label}</text>')
out.append(f'<path d="M{A0} {B1 - 6}V{B0}H{A1}' + "".join(f"M{A0} {ty(10.0 ** e):.1f}h-4" for e in (-10, 0, 10))
           + "".join(f"M{mx(10.0 ** e):.1f} {B0}v4" for e in (10, 20, 30)) + f'" fill="none" stroke="{INK}"/>')
for e, s in ((-10, "10⁻¹⁰"), (0, "1"), (10, "10¹⁰")):
    out.append(f'<text x="{A0 - 8}" y="{ty(10.0 ** e) + 5:.1f}" text-anchor="end">{s}</text>')
for e, s in ((10, "10¹⁰"), (20, "10²⁰"), (30, "10³⁰")):
    out.append(f'<text x="{mx(10.0 ** e):.1f}" y="{B0 + 19}" text-anchor="middle">{s}</text>')
out.append(f'<text x="{(A0 + A1) / 2:.0f}" y="{B0 + 42}" text-anchor="middle">mass (kg)</text>')
out.append(f'<text x="{A1}" y="20" text-anchor="end">Hawking temperature (K)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

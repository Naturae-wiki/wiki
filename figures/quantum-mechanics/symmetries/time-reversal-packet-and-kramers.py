"""Reversing a free packet, and level pairs that time reversal protects.

Left: mean position (line) and mean plus or minus one spread (band) of a free electron packet with
initial spread 1 nm and velocity 1e5 m/s. At t = 34.6 fs the state is time reversed; the packet
returns and contracts. Middle and right: levels of H = D Sz^2 + E (Sx^2 - Sy^2) (S in units of hbar)
for spin 1 and spin 3/2, computed by diagonalizing the matrices.
Used by content/quantum-mechanics/symmetries/time-reversal.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/symmetries/time-reversal-packet-and-kramers.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import hbar, m_e

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 310
TAU = 2 * m_e * 1e-18 / hbar * 1e15        # spreading time in fs for sigma0 = 1 nm
T, V = 2 * TAU, 0.1                        # reversal time (fs), velocity (nm/fs)
Y0, Y1 = 256, 40


def px(t):
    return 48 + t / 75 * 270


def py(x):
    return Y0 - (x + 2) / 9 * (Y0 - Y1)


def state(t):
    s = t if t <= T else 2 * T - t         # after the reversal the history runs backwards
    return V * s, np.sqrt(1 + (s / TAU) ** 2)


def levels(s, e):
    m = np.arange(s, -s - 1, -1)
    up = np.diag(np.sqrt(s * (s + 1) - m[1:] * (m[1:] + 1)), 1)
    sx, sy = (up + up.T) / 2, (up - up.T) / 2j
    return np.linalg.eigvalsh(np.diag(m * m) + e * (sx @ sx - sy @ sy))


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
ts = [2 * T * i / 48 for i in range(49)]
top = [f"{px(t):.1f},{py(sum(state(t))):.1f}" for t in ts]
bot = [f"{px(t):.1f},{py(state(t)[0] - state(t)[1]):.1f}" for t in ts]
out.append(f'<polygon points="{" ".join(top + bot[::-1])}" fill="{BLUE}" fill-opacity="0.18" stroke="{BLUE}"/>')
out.append(f'<g fill="none"><path d="M{px(0):.1f} {py(0):.1f}L{px(T):.1f} {py(V * T):.1f}L{px(2 * T):.1f} {py(0):.1f}" '
           f'stroke="{BLUE}" stroke-width="2"/>'
           f'<path d="M{px(T):.1f} {Y0}V{Y1}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="6 4"/>'
           f'<path d="M48 {Y1}V{Y0}H318' + "".join(f"M{px(t):.1f} {Y0}v4" for t in (0, 20, 40, 60))
           + "".join(f"M48 {py(x):.1f}h-4" for x in (-2, 0, 2, 4, 6)) + f'" stroke="{INK}"/></g>')
out.append('<g text-anchor="middle">' + "".join(f'<text x="{px(t):.1f}" y="{Y0 + 17}">{t}</text>' for t in (0, 20, 40, 60)))
out.append(f'<text x="183" y="{Y0 + 38}">time (fs)</text><text x="{px(T):.1f}" y="32" fill="{RED}">Θ applied</text>'
           f'<text transform="translate(16 148) rotate(-90)">position (nm)</text></g>')
out.append('<g text-anchor="end">' + "".join(
    f'<text x="41" y="{py(x) + 4:.1f}">{str(x).replace("-", "−")}</text>' for x in (-2, 0, 2, 4, 6)) + '</g>')

es = np.linspace(0, 0.3, 13)
for x0, s, color, dash, name in ((390, 1, RED, ' stroke-dasharray="7 3"', "spin 1"),
                                 (536, 1.5, BLUE, "", "spin 3/2")):
    fx = lambda e: x0 + e / 0.3 * 100
    fy = lambda v: Y0 - v / 2.6 * (Y0 - Y1)
    L = np.array([levels(s, e) for e in es])
    if s == 1.5:
        assert np.allclose(L[:, 0], L[:, 1]) and np.allclose(L[:, 2], L[:, 3])
        L = L[:, ::2]
    out.append(f'<g fill="none" stroke="{color}" stroke-width="2.4"{dash}>' + "".join(
        f'<polyline points="{" ".join(f"{fx(e):.1f},{fy(v):.1f}" for e, v in zip(es, L[:, k]))}"/>'
        for k in range(L.shape[1])) + "</g>")
    out.append(f'<path d="M{x0} {Y1}V{Y0}H{x0 + 104}' + "".join(f"M{fx(e):.1f} {Y0}v4" for e in (0, .1, .2, .3))
               + "".join(f"M{x0} {fy(v):.1f}h-4" for v in (0, 1, 2)) + f'" fill="none" stroke="{INK}"/>')
    out.append('<g text-anchor="middle">' + "".join(
        f'<text x="{fx(e):.1f}" y="{Y0 + 17}">{e:g}</text>' for e in (0, .1, .2, .3))
        + f'<text x="{x0 + 52}" y="32" fill="{color}">{name}</text>'
        + f'<text x="{x0 + 52}" y="{Y0 + 38}">{it("E")} / {it("D")}</text></g>')
    out.append('<g text-anchor="end">' + "".join(
        f'<text x="{x0 - 7}" y="{fy(v) + 4:.1f}">{v}</text>' for v in (0, 1, 2)) + '</g>')
    for k in range(L.shape[1]):
        dy = -12 if s == 1.5 else -8 if k == 0 else (22 if k == 1 else -16)
        out.append(f'<text x="{x0 + 45}" y="{fy(L[6, k]) + dy:.1f}" font-size="11">{"1 state" if s == 1 else "2 states"}</text>')
out.append(f'<text transform="translate(366 148) rotate(-90)" text-anchor="middle">energy / D</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

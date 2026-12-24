"""Asymptotic freedom of QCD.

Left: first beta-function coefficient b0 = 11 - 2 n_f / 3 against the number of quark flavours.
Right: the strong coupling against the energy scale, from the one-loop (dashed) and two-loop
(solid) beta functions, both fixed to 0.1176 at the Z mass, with 5 flavours above 4.18 GeV,
4 between 1.27 and 4.18 GeV and 3 below. Points: values extracted by the CMS experiment from jets
(arXiv:2412.16665, table 3) and one determination from tau decays (arXiv:2203.08271, eq. 3.5).
Used by content/quantum-field-theory/renormalization/asymptotic-freedom.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/renormalization/strong-coupling-running.py
"""
from math import log, log10, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 330
YT, YB = 30, 276
A_Z, M_Z, M_B, M_C = 0.1176, 91.1876, 4.18, 1.27
CMS = [(103.06, .1160, .0014, .0012), (266.63, .1019, .0008, .0009),
       (464.31, .0947, .0009, .0008), (753.66, .0898, .0008, .0007), (1600.5, .0821, .0010, .0008)]
TAU = (1.777, .328, .013, .013)


def beta(a, n, loops):
    """d alpha_s / d ln(mu)."""
    b0, b1 = 11 - 2 * n / 3, 102 - 38 * n / 3
    return -b0 * a * a / (2 * pi) - (b1 * a ** 3 / (8 * pi * pi) if loops == 2 else 0)


def run(loops):
    """List of (Q, alpha_s) by Runge-Kutta steps in ln(mu), down and up from the Z mass."""
    pts = [(M_Z, A_Z)]
    for sign, end in ((-1, 1.4), (1, 2500)):
        t, a, h = log(M_Z), A_Z, sign * 0.01
        while (t - log(end)) * sign < 0:
            q = 2.718281828459045 ** (t + h / 2)
            n = 5 if q > M_B else 4 if q > M_C else 3
            k1 = beta(a, n, loops)
            k2 = beta(a + h * k1 / 2, n, loops)
            k3 = beta(a + h * k2 / 2, n, loops)
            k4 = beta(a + h * k3, n, loops)
            a += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
            t += h
            pts.append((2.718281828459045 ** t, a))
    return sorted(pts)


def px(n):
    return 52 + n / 20 * 236


def py(b):
    return YB - (b + 3) / 15 * (YB - YT)


def qx(q):
    return 392 + log10(q) / 3.4 * 274


def qy(a):
    return YB - a / 0.4 * (YB - YT)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
out.append(f'<rect x="{px(0):.1f}" y="{YT}" width="{px(16.5) - px(0):.1f}" height="{py(0) - YT:.1f}" '
           f'fill="{BLUE}" fill-opacity="0.09"/>')
out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<path d="M{px(0):.1f} {YT}V{YB}M{px(0):.1f} {py(0):.1f}H{px(20):.1f}'
           + "".join(f"M{px(n):.1f} {py(0):.1f}v4" for n in (5, 10, 15, 20))
           + "".join(f"M{px(0):.1f} {py(b):.1f}h-4" for b in (0, 5, 10)) + '"/>')
out.append(f'<path d="M{px(0):.1f} {py(11):.1f}H{px(20):.1f}" stroke="{GREEN}" stroke-dasharray="7 4"/>')
out.append(f'<path d="M{px(0):.1f} {py(11):.1f}L{px(20):.1f} {py(11 - 40 / 3):.1f}" '
           f'stroke="{BLUE}" stroke-width="2.2"/>')
out.append(f'<path d="M{qx(1):.1f} {YT}V{YB}H{qx(2500):.1f}'
           + "".join(f"M{qx(10 ** k):.1f} {YB}v5" for k in range(4))
           + "".join(f"M{qx(m * 10 ** k):.1f} {YB}v3" for k in range(3) for m in range(2, 10))
           + "".join(f"M{qx(1):.1f} {qy(a):.1f}h-4" for a in (0, .1, .2, .3, .4)) + '"/>')
for loops, dash in ((2, ""), (1, ' stroke-dasharray="6 4"')):
    p = " ".join(f"{qx(q):.1f},{qy(a):.1f}" for q, a in run(loops)[::8] if a < 0.4)
    out.append(f'<polyline points="{p}" stroke="{BLUE if loops == 2 else INK}" '
               f'stroke-width="{2.2 if loops == 2 else 1.3}"{dash}/>')
for q, a, up, dn in CMS + [TAU]:
    out.append(f'<path d="M{qx(q):.1f} {qy(a + up):.1f}V{qy(a - dn):.1f}" stroke="{RED}" stroke-width="2"/>')
out.append("</g>")
for q, a, *_ in CMS:
    out.append(f'<circle cx="{qx(q):.1f}" cy="{qy(a):.1f}" r="3.6" fill="{RED}"/>')
out.append(f'<rect x="{qx(TAU[0]) - 4:.1f}" y="{qy(TAU[1]) - 4:.1f}" width="8" height="8" fill="{RED}"/>')
out.append(f'<circle cx="{px(6):.1f}" cy="{py(7):.1f}" r="4.5" fill="{RED}"/>')
out.append(f'<circle cx="{px(16.5):.1f}" cy="{py(0):.1f}" r="4.5" fill="#fff" stroke="{INK}" stroke-width="2"/>')
out.append('<g text-anchor="middle">')
for n in (5, 10, 20):
    out.append(f'<text x="{px(n):.1f}" y="{py(0) + 18:.1f}">{n}</text>')
out.append(f'<text x="{px(16.5) - 12:.1f}" y="{py(0) + 18:.1f}">16.5</text>')
for k in range(4):
    out.append(f'<text x="{qx(10 ** k):.1f}" y="{YB + 18}">{10 ** k}</text>')
out.append(f'<text x="{px(10):.1f}" y="{YB + 38}">number of quark flavours</text>')
out.append(f'<text x="{(qx(1) + qx(2500)) / 2:.1f}" y="{YB + 38}">energy scale Q / GeV</text>')
out.append(f'<text transform="translate(16 {(YT + YB) / 2}) rotate(-90)">coefficient b₀</text>')
out.append(f'<text transform="translate(350 {(YT + YB) / 2}) rotate(-90)">strong coupling αₛ</text></g>')
out.append('<g text-anchor="end">')
for b in (0, 5, 10):
    out.append(f'<text x="{px(0) - 8:.1f}" y="{py(b) + 4:.1f}">{b}</text>')
for a in (0, .1, .2, .3, .4):
    out.append(f'<text x="{qx(1) - 8:.1f}" y="{qy(a) + 4:.1f}">{a:.1f}</text>')
out.append("</g>")
T = [(px(7.5), py(11) - 6, GREEN, "gluons alone: 11"), (px(6) + 8, py(7) - 6, RED, "QCD: 7"),
     (px(0.7), py(0.8), BLUE, "asymptotically free"), (px(8), py(-2.4), INK, "not free: screening"),
     (qx(1.777) + 9, qy(.328) - 3, RED, "from τ decays"), (qx(150), qy(.1) - 20, RED, "from jets (CMS)")]
for x, y, c, s in T:
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}">{s}</text>')
out.append(f'<path d="M520 56h26" stroke="{BLUE}" stroke-width="2.2"/><text x="552" y="60">two loops</text>')
out.append(f'<path d="M520 76h26" stroke="{INK}" stroke-width="1.3" stroke-dasharray="6 4"/>'
           f'<text x="552" y="80">one loop</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

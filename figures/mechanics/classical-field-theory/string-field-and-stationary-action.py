"""From beads to a field, and the action as a function of the history.

(a) Beads joined by stretched threads, and the string they become when the spacing a goes to zero.
(b) Histories of the amplitude q(t) of the lowest mode u = q(t) sin(pi x / l), all with the same
end values: the solution A cos(omega t) (eps = 0) and trial histories moved towards the straight
line A (1 - t/tau) (eps = 1). (c) Action of each history, S(eps), least and flat at eps = 0.
Numbers: l = 1 m, T = 100 N, mu = 0.01 kg/m, A = 1 cm, tau = quarter of a period = 5 ms.
Used by content/mechanics/classical-field-theory/lagrangian-density.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/classical-field-theory/string-field-and-stationary-action.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 290
LEN, TEN, MU, AMP = 1.0, 100.0, 0.01, 0.01
OMEGA = pi / LEN * sqrt(TEN / MU)
TAU = pi / (2 * OMEGA)


def history(eps, t):
    """Amplitude q(t) of the trial history."""
    q = AMP * cos(OMEGA * t)
    return q + eps * (AMP * (1 - t / TAU) - q)


def action(eps, n=2000):
    """S = (mu l / 4) * integral of (q'^2 - omega^2 q^2) dt, midpoint rule."""
    h = TAU / n
    s = 0.0
    for i in range(n):
        q0, q1 = history(eps, i * h), history(eps, (i + 1) * h)
        s += ((q1 - q0) / h) ** 2 * h - OMEGA ** 2 * ((q0 + q1) / 2) ** 2 * h
    return MU * LEN / 4 * s


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def poly(pts, color, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="2" {extra}/>'


def shape(s):
    return 26 * sin(pi * s) + 13 * sin(2 * pi * s)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">']
# (a) beads and string
XA, WA, YB, YS = 20, 170, 112, 230
beads = [(XA + WA * j / 8, YB - shape(j / 8)) for j in range(9)]
out.append(f'<path d="M{XA} {YB}h{WA}M{XA} {YS}h{WA}" stroke-dasharray="3 3"/>')
out.append(poly(beads, INK).replace('stroke-width="2"', 'stroke-width="1"'))
out.append(poly([(XA + WA * i / 40, YS - shape(i / 40)) for i in range(41)], BLUE))
x3, y3 = beads[3]
out.append(f'<path d="M{x3:.1f} {YB}V{y3 + 6:.1f}" stroke="{RED}" stroke-width="1.5"/>')
xs, ys = XA + WA * 0.35, YS - shape(0.35)
out.append(f'<path d="M{xs:.1f} {YS}V{ys + 2:.1f}" stroke="{RED}" stroke-width="1.5"/>')
x6 = beads[6][0]
out.append(f'<path d="M{x6:.1f} {YB + 10}v8M{beads[7][0]:.1f} {YB + 10}v8M{x6:.1f} {YB + 14}H{beads[7][0]:.1f}"/>')
# (b) histories
XB0, XB1, Y0, Y1 = 258, 420, 235, 50


def bx(t):
    return XB0 + t / TAU * (XB1 - XB0)


def by(q):
    return Y0 - q / AMP / 1.1 * (Y0 - Y1)


out.append(f'<path d="M{XB0} {Y1}V{Y0}H{XB1}M{XB0} {by(AMP):.1f}h-4M{XB1} {Y0}v4"/>')
CASES = [(-1.0, GREEN, 'stroke-dasharray="2 4"'), (0.0, BLUE, ""), (1.0, RED, 'stroke-dasharray="7 4"')]
for eps, col, d in CASES:
    out.append(poly([(bx(TAU * i / 30), by(history(eps, TAU * i / 30))) for i in range(31)], col, d))
# (c) action in microjoule seconds
XC0, XC1, SMAX = 486, 646, 14.0


def cx(e):
    return XC0 + (e + 1.3) / 2.6 * (XC1 - XC0)


def cy(s):
    return Y0 - s / SMAX * (Y0 - Y1)


out.append(f'<path d="M{XC0} {Y1}V{Y0}H{XC1}' + "".join(f"M{XC0} {cy(s):.1f}h-4" for s in (0, 5, 10))
           + "".join(f"M{cx(e):.1f} {Y0}v4" for e in (-1, 0, 1)) + '"/>')
vals = [-1.2 + 0.08 * i for i in range(31)]
out.append(poly([(cx(e), cy(action(e) * 1e6)) for e in vals], INK))
out.append("</g>")
for x, y in beads:
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4"/>')
for (eps, col, _), mk in zip(CASES, "tcs"):
    x, y = cx(eps), cy(action(eps) * 1e6)
    if mk == "c":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{col}"/>')
    elif mk == "s":
        out.append(f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{col}"/>')
    else:
        out.append(f'<path d="M{x:.1f} {y - 6:.1f}l5.5 10h-11z" fill="{col}"/>')
# text
out.append(f'<text x="8" y="18">(a) beads become a field</text><text x="222" y="18">(b) trial histories</text>'
           f'<text x="448" y="18">(c) action of each</text>')
out.append(f'<text x="{XA}" y="52">spacing {it("a")}, mass {it("μa")}</text>')
out.append(f'<text x="{x3 - 6:.1f}" y="{YB + 18}" fill="{RED}">{it("u")}<tspan font-size="11" dy="3">3</tspan></text>')
out.append(f'<text x="{(x6 + beads[7][0]) / 2 - 4:.1f}" y="{YB + 31}">{it("a")}</text>')
out.append(f'<text x="{XA}" y="172">limit {it("a")} → 0</text>')
out.append(f'<text x="{xs - 14:.1f}" y="{YS + 17}" fill="{RED}">{it("u")}({it("x")}, {it("t")})</text>')
out.append(f'<text x="{XB0 - 8}" y="{by(AMP) + 4:.1f}" text-anchor="end">{it("A")}</text>')
out.append(f'<text x="{XB0 - 8}" y="{Y0 + 4}" text-anchor="end">0</text>')
out.append(f'<text x="{XB0}" y="44" text-anchor="middle">{it("q")}</text>')
out.append(f'<text x="{XB0 - 3}" y="{Y0 + 18}">0</text><text x="{XB1 - 14}" y="{Y0 + 18}">5 ms</text>')
out.append(f'<text x="322" y="{Y0 + 36}">time {it("t")}</text>')
out.append(f'<text x="340" y="70" fill="{GREEN}">{it("ε")} = −1</text>')
tl = 0.62 * TAU
out.append(f'<path d="M398 106L{bx(tl) + 2:.1f} {by(history(0, tl)) - 1:.1f}" stroke="{BLUE}" stroke-width="0.8"/>')
out.append(f'<text x="396" y="102" fill="{BLUE}">{it("ε")} = 0</text>')
out.append(f'<text x="276" y="{by(0.0022):.1f}" fill="{RED}">{it("ε")} = 1</text>')
for s in (0, 5, 10):
    out.append(f'<text x="{XC0 - 8}" y="{cy(s) + 4:.1f}" text-anchor="end">{s}</text>')
for e in (-1, 0, 1):
    out.append(f'<text x="{cx(e) - (8 if e < 0 else 4):.1f}" y="{Y0 + 18}">{str(e).replace("-", "−")}</text>')
out.append(f'<text x="{XC0 - 30}" y="42">{it("S")} (μJ s)</text><text x="{cx(0) - 34:.1f}" y="{Y0 + 36}">deviation {it("ε")}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(action(0) * 1e6, action(1) * 1e6, action(-1) * 1e6)

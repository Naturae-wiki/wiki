"""Three one-loop beta functions and the running couplings they produce.

The coupling x is rescaled so that the coefficients are 1:
  growing:       dx/dt = x^2         (QED, or phi^4 in four dimensions)
  decreasing:    dx/dt = -x^2        (non-abelian gauge theory with few matter fields)
  fixed point:   dx/dt = -x + x^2    (phi^4 below four dimensions, zero at x = 1)
with t the logarithm of the scale mu. Left: the functions, with arrows towards larger mu.
Right: the exact solutions x(t).
Used by content/quantum-field-theory/renormalization/beta-functions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/renormalization/beta-function-flows.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 330
YT, YB = 34, 280
X_MAX, B_MIN, B_MAX = 1.5, -1.0, 1.0
T_MIN, T_MAX, C_MAX = -4.0, 4.0, 1.5
DASH = {RED: "", BLUE: "8 4", GREEN: "2 4"}


def px(x):
    return 56 + x / X_MAX * 250


def py(b):
    return YB - (b - B_MIN) / (B_MAX - B_MIN) * (YB - YT)


def qx(t):
    return 402 + (t - T_MIN) / (T_MAX - T_MIN) * 262


def qy(c):
    return YB - c / C_MAX * (YB - YT)


def poly(pts, color):
    d = f' stroke-dasharray="{DASH[color]}"' if DASH[color] else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="2.2"{d}/>'


BETA = [(RED, lambda x: x * x), (BLUE, lambda x: -x * x), (GREEN, lambda x: x * x - x)]
# Solutions with value x0 at t = 0
SOL = [(RED, lambda t: 0.3 / (1 - 0.3 * t) if t < 3.33 else 9),
       (BLUE, lambda t: 0.35 / (1 + 0.35 * t) if t > -2.85 else 9),
       (GREEN, lambda t: 1 / (1 + (1 / 0.8 - 1) * exp(t))),
       (GREEN, lambda t: 1 / (1 + (1 / 1.05 - 1) * exp(t)) if t < 3 else 9)]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
out.append(f'<path d="M{px(0):.1f} {YT}V{YB}M{px(0):.1f} {py(0):.1f}H{px(X_MAX):.1f}"/>')
out.append(f'<path d="M{qx(T_MIN):.1f} {YT}V{YB}H{qx(T_MAX):.1f}"/>')
out.append('<path d="' + "".join(f"M{px(0):.1f} {py(b):.1f}h-4" for b in (-1, 0, 1))
           + "".join(f"M{px(x):.1f} {py(0):.1f}v4" for x in (0.5, 1, 1.5))
           + "".join(f"M{qx(t):.1f} {YB}v4" for t in (-4, -2, 0, 2, 4))
           + "".join(f"M{qx(T_MIN):.1f} {qy(c):.1f}h-4" for c in (0, 0.5, 1, 1.5)) + '"/>')
for c, f in BETA:
    out.append(poly([(px(i / 40), py(f(i / 40))) for i in range(61) if abs(f(i / 40)) <= 1], c))
for c, f in SOL:
    pts = [(qx(t), qy(f(t))) for t in (i / 20 - 4 for i in range(161)) if 0 <= f(t) <= C_MAX]
    out.append(poly(pts, c))
out.append("</g>")
# arrows along the axis direction of increasing mu, placed on the curves
for c, f, x, s in [(RED, BETA[0][1], 0.6, 1), (RED, BETA[0][1], 0.85, 1),
                   (BLUE, BETA[1][1], 0.6, -1), (BLUE, BETA[1][1], 0.85, -1),
                   (GREEN, BETA[2][1], 0.35, -1), (GREEN, BETA[2][1], 0.7, -1),
                   (GREEN, BETA[2][1], 1.25, 1)]:
    a, b = px(x), py(f(x))
    out.append(f'<path d="M{a + 8 * s:.1f} {b:.1f}l{-12 * s} -5v10z" fill="{c}"/>')
out.append(f'<circle cx="{px(1):.1f}" cy="{py(0):.1f}" r="4.5" fill="#fff" stroke="{GREEN}" '
           f'stroke-width="2"/>')
out.append(f'<circle cx="{px(0):.1f}" cy="{py(0):.1f}" r="4" fill="{INK}"/>')
out.append('<g text-anchor="middle">')
for b in (-1, 0, 1):
    out.append(f'<text x="{px(0) - 8:.1f}" y="{py(b) + 4:.1f}" text-anchor="end">'
               f'{str(b).replace("-", "−")}</text>')
for x in (0.5, 1.5):
    out.append(f'<text x="{px(x):.1f}" y="{py(0) + 17:.1f}">{x}</text>')
out.append(f'<text x="{px(1) + 8:.1f}" y="{py(0) + 17:.1f}">1</text>')
for t in (-4, -2, 0, 2, 4):
    out.append(f'<text x="{qx(t):.1f}" y="{YB + 17}">{str(t).replace("-", "−")}</text>')
for c in (0, 0.5, 1, 1.5):
    out.append(f'<text x="{qx(T_MIN) - 8:.1f}" y="{qy(c) + 4:.1f}" text-anchor="end">{c}</text>')
out.append(f'<text x="{(px(0) + px(X_MAX)) / 2:.0f}" y="{YB + 38}">coupling x (arrows: larger μ)</text>')
out.append(f'<text x="{(qx(T_MIN) + qx(T_MAX)) / 2:.0f}" y="{YB + 38}">t = '
           f'ln(μ/μ₀)</text>')
out.append(f'<text transform="translate(18 {(YT + YB) / 2}) rotate(-90)">dx/dt</text>')
out.append(f'<text transform="translate(362 {(YT + YB) / 2}) rotate(-90)">coupling x</text>')
out.append(f'<text x="{(px(0) + px(X_MAX)) / 2:.0f}" y="16">beta functions</text>')
out.append(f'<text x="{(qx(T_MIN) + qx(T_MAX)) / 2:.0f}" y="16">running couplings</text></g>')
for x, y, c, s in [(px(0.36), py(0.62), RED, f"+x²"), (px(0.36), py(-0.68), BLUE, f"−x²"),
                   (px(1.13), py(-0.42), GREEN, f"−x + x²"),
                   (qx(2.55), qy(1.0), RED, "grows"), (qx(-1.95), qy(1.28), BLUE, "decreases"),
                   (qx(-3.8), qy(0.86), GREEN, "fixed point")]:
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}">{s}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

"""Two equal masses on springs with a weak coupling spring, passing the motion to each other.

Top: the setup. Below: x1(t) and x2(t) for m = 1 kg, k = 100 N/m, coupling 5 N/m, with mass 1
released from rest at x1 = A; dashed, the slow envelopes.
Used by content/mechanics/oscillations/coupled-oscillators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/coupled-oscillators-energy-exchange.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 390


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def poly(points, color=INK, width=2, dash=""):
    path("M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in points), color, width, dash)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def spring(x0, x1, y, coils, color=INK, width=1.3):
    """Zigzag spring from x0 to x1 at height y."""
    lead, n = 8, 2 * coils
    step = (x1 - x0 - 2 * lead) / n
    d = f"M{x0} {y}h{lead}" + "".join(
        f"L{x0 + lead + (i + 0.5) * step:.1f} {y + (-8 if i % 2 else 8)}" for i in range(n))
    path(d + f"L{x1 - lead:.1f} {y}H{x1}", color, width)


# --- Setup ---
YS = 46
for xw, s in ((60, -1), (600, 1)):
    path(f"M{xw} {YS - 24}V{YS + 24}" + "".join(f"M{xw} {YS - 24 + 12 * i}l{8 * s} 8" for i in range(4)), INK, 1.5)
spring(60, 200, YS, 7)
spring(248, 412, YS, 5, OCHRE, 1.8)
spring(460, 600, YS, 7)
for x, c, n in ((200, BLUE, "1"), (412, RED, "2")):
    out.append(f'<rect x="{x}" y="{YS - 18}" width="48" height="36" fill="{c}" fill-opacity="0.18" stroke="{c}" stroke-width="1.5"/>')
    text(x + 24, YS + 4, it("m"), "middle")
    path(f"M{x + 24} {YS + 27}h34m-6 -3.5l6 3.5l-6 3.5", c, 1.3)
    text(x + 64, YS + 32, it("x") + "₁₂"[int(n) - 1], "start", c)
text(130, YS - 16, it("k"), "middle")
text(530, YS - 16, it("k"), "middle")
text(330, YS - 16, it("κ"), "middle", OCHRE)

# --- Motion ---
W1, W2 = sqrt(100), sqrt(110)
MEAN, HALF = (W1 + W2) / 2, (W2 - W1) / 2
TMAX, X0, X1, AMP = 13.0, 62, 640, 48


def tx(t):
    return X0 + t / TMAX * (X1 - X0)


def panel(yc, fast, slow, color, label):
    path(f"M{X0} {yc - 58}V{yc + 58}M{X0 - 4} {yc - AMP}h4M{X0 - 4} {yc}h4M{X0 - 4} {yc + AMP}h4")
    path(f"M{X0} {yc}H{X1}", INK, 0.6)
    n = 330
    poly([(tx(TMAX * i / n), yc - AMP * fast(MEAN * TMAX * i / n) * slow(HALF * TMAX * i / n))
          for i in range(n + 1)], color, 1.3)
    for s in (1, -1):
        poly([(tx(TMAX * i / 40), yc - s * AMP * abs(slow(HALF * TMAX * i / 40))) for i in range(41)], INK, 1.1, "5 3")
    for v, s in ((1, it("A")), (0, "0"), (-1, "−" + it("A"))):
        text(X0 - 8, yc - v * AMP + 4, s, "end")
    text(22, yc + 4, label, "middle", color, ' font-size="14"')


panel(160, cos, cos, BLUE, it("x") + "₁")
panel(288, sin, sin, RED, it("x") + "₂")
YB = 346
path(f"M{X0} {YB}H{X1}" + "".join(f"M{tx(t):.1f} {YB}v4" for t in range(0, 14, 2)))
for t in range(0, 14, 2):
    text(tx(t), YB + 18, str(t), "middle")
text((X0 + X1) / 2, YB + 36, f'time {it("t")} (s)', "middle")
tt = tx(pi / (W2 - W1))
path(f"M{tt:.1f} 98V{YB}", GREEN, 1.3, "2 3")
text(tt, 94, "all the energy in mass 2, 6.4 s", "middle", GREEN)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

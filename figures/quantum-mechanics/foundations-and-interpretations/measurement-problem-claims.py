"""The measurement problem.

Left: three claims that cannot all be true, and which kind of approach gives up each. Right: probability
p = p0^2 + p1^2 + 2 p0 p1 eta^N of the test result that reveals the superposition, for p0 = 0.36,
p1 = 0.64, against the number N of unobserved particles that recorded the outcome.
Used by content/quantum-mechanics/foundations-and-interpretations/measurement-problem.md.
Run: python figures/quantum-mechanics/foundations-and-interpretations/measurement-problem-claims.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", size=12, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra=""):
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="none"{extra}/>')


P0, P1 = 0.36, 0.64
COLLAPSE = P0**2 + P1**2

# --- Left: the three claims ---
text(160, 20, "Three claims, not all true", extra=' font-weight="bold"')
ROWS = [("1  The state is complete", "given up by: hidden variables", "read differently: state as information"),
        ("2  Evolution is always linear", "given up by: objective collapse", ""),
        ("3  Each measurement has one result", "given up by: many worlds", "")]
for i, (claim, a, b) in enumerate(ROWS):
    y = 34 + 94 * i
    out.append(f'<rect x="12" y="{y}" width="296" height="80" rx="6" fill="none" stroke="{INK}" '
               'stroke-width="1.4"/>')
    text(24, y + 24, claim, anchor="start", size=13)
    text(38, y + 46, a, RED, "start")
    if b:
        text(38, y + 65, b, BLUE, "start")

# --- Right: the test probability ---
X, Y = (lambda n: 385 + n / 100 * 270), (lambda p: 258 - (p - 0.5) / 0.5 * 215)
text(520, 20, "Telling superposition from collapse", extra=' font-weight="bold"')
path(f"M{X(0)} {Y(1):.1f}V{Y(0.5):.1f}H{X(100):.1f}")
for n in range(0, 101, 25):
    path(f"M{X(n):.1f} {Y(0.5):.1f}v4")
    text(X(n), Y(0.5) + 18, n)
for p in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
    path(f"M{X(0)} {Y(p):.1f}h-4")
    text(X(0) - 8, Y(p) + 4, f"{p:.1f}", anchor="end")
text(520, 296, "number N of unobserved particles")
text(0, 0, "probability of result Φ", extra=' transform="translate(346 150) rotate(-90)"')
for eta, color, dash in ((0.99, BLUE, ""), (0.9, GREEN, ' stroke-dasharray="7 4"')):
    path("M" + "L".join(f"{X(n):.1f} {Y(COLLAPSE + 2 * P0 * P1 * eta**n):.1f}" for n in range(0, 101, 2)),
         color, 2, dash)
path(f"M{X(0)} {Y(COLLAPSE):.1f}H{X(100):.1f}", RED, 1.6, ' stroke-dasharray="2 3"')
text(X(60), Y(0.835), "unitary, η = 0.99", BLUE, "start")
text(X(17), Y(0.645), "unitary, η = 0.90", GREEN, "start")
text(X(100), Y(COLLAPSE) + 14, f"after collapse: {COLLAPSE:.3f}", RED, "end")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

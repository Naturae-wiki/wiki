"""Entropy current along a copper bar in steady heat conduction.

100 W enter at 350 K and leave at 300 K, 2 cm further on. The energy current is the same at every
section, the entropy current P/T grows: the difference is the entropy produced in between.
Used by content/thermodynamics/irreversible-thermodynamics/entropy-production.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/irreversible-thermodynamics/entropy-current-along-bar.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="start", color=INK, size=12, rot=None):
    """Text at a pixel position; rot turns it about that point."""
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{turn}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def dot(x, y, color=INK, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def head(x, y, dx, dy, color=INK, s=8):
    """Arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<polygon points="{x:.1f},{y:.1f} {x - a - b * .45:.1f},{y - b + a * .45:.1f} '
               f'{x - a + b * .45:.1f},{y - b - a * .45:.1f}" fill="{color}"/>')


def write(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
           f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")

P, TH, TC, K, A = 100.0, 350.0, 300.0, 400.0, 1e-4     # W, K, K, W/(m K), m^2
LENGTH = K * A * (TH - TC) / P                         # 0.02 m
X0, X1, Y0, Y1 = 150, 520, 292, 128
S0, S1 = 0.28, 0.34                                    # vertical range, W/K


def temp(f):
    """Temperature at the fraction f of the length (linear profile)."""
    return TH + (TC - TH) * f


def px(f):
    return X0 + f * (X1 - X0)


def py(s):
    return Y0 - (s - S0) / (S1 - S0) * (Y0 - Y1)


# The bar with its energy and entropy currents.
out.append(f'<rect x="{X0}" y="34" width="{X1 - X0}" height="52" fill="{OCHRE}" '
           f'fill-opacity="0.18" stroke="{INK}"/>')
text((X0 + X1) / 2, 26, "copper bar, 2 cm long, 1 cm² in section", "middle")
text(X0 + 8, 64, "350 K")
text(X1 - 8, 64, "300 K", "end")
text((X0 + X1) / 2, 64, "entropy produced: 0.048 W/K", "middle", RED)
for x in (X0 - 72, X1 + 12):
    path(f"M{x} 46h52", OCHRE, 3)
    head(x + 60, 46, 1, 0, OCHRE, 10)
for x, s in ((X0 - 72, P / TH), (X1 + 12, P / TC)):
    w = 8 * s / (P / TH)
    path(f"M{x} 74h50", BLUE, round(w, 2))
    head(x + 62, 74, 1, 0, BLUE, 14)
text(X0 - 12, 36, "100 W", "end", OCHRE)
text(X1 + 12, 36, "100 W", "start", OCHRE)
text(X0 - 8, 98, "0.286 W/K", "end", BLUE)
text(X1 + 8, 98, "0.333 W/K", "start", BLUE)

# Entropy current against position.
pts = [(px(i / 20), py(P / temp(i / 20))) for i in range(21)]
area = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f"V{py(P / TH):.1f}Z"
out.append(f'<path d="{area}" fill="{RED}" fill-opacity="0.15"/>')
path(f"M{X0} {Y1}V{Y0}H{X1}")
path(f"M{X0} {py(P / TH):.1f}H{X1}", INK, 1, "4 4")
curve(pts, BLUE, 2.4)
for f, s in ((0, "0"), (0.5, "1"), (1, "2")):
    path(f"M{px(f):.1f} {Y0}v5")
    text(px(f), Y0 + 19, s, "middle")
for s in (0.28, 0.30, 0.32, 0.34):
    path(f"M{X0} {py(s):.1f}h-5")
    text(X0 - 9, py(s) + 4, f"{s:.2f}", "end")
text((X0 + X1) / 2, Y0 + 40, "distance from the hot end (cm)", "middle")
text(X0 - 56, (Y0 + Y1) / 2, "entropy current (W/K)", "middle", rot=-90)
text(px(0.36), py(0.311), "P/T", "end", BLUE)
text(px(0.97), py(0.2885), "entropy that entered", "end")
xb = X1 + 12
path(f"M{xb - 4} {py(P / TH):.1f}h8M{xb - 4} {py(P / TC):.1f}h8M{xb} {py(P / TH):.1f}V{py(P / TC):.1f}", RED, 1.5)
text(xb + 9, (py(P / TH) + py(P / TC)) / 2, "produced", "start", RED)
text(xb + 9, (py(P / TH) + py(P / TC)) / 2 + 16, "in the bar", "start", RED)
write(660, 345)

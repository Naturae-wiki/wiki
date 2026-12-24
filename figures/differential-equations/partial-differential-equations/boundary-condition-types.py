"""Which data a PDE problem needs, and what the choice at one end does.

Left: steady temperature in a 1 m rod (u'' = 0) with the left end at 100 C and three different
conditions at the right end. Right: where data are given for an elliptic, a parabolic and a
hyperbolic problem.

Used by content/differential-equations/partial-differential-equations/boundary-and-initial-conditions.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/partial-differential-equations/boundary-condition-types.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    """Text rotated to read upwards, for the vertical axis."""
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{da}{extra}/>')


def line(pts, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


# --- Left: the rod, k = 50 W/(m K), h = 10 W/(m^2 K), surroundings at 20 C ---
K, HC, T0, TINF = 50.0, 10.0, 100.0, 20.0
px = lambda x: 52 + 220 * x
py = lambda u: 262 - 2.0 * u
slope = HC * (TINF - T0) / (K + HC)     # from -K m = HC (T0 + m - TINF), with L = 1 m
path(f"M{px(0):.1f} 42V{py(0):.1f}H{px(1):.1f}")
path("".join(f"M{px(0):.1f} {py(u):.1f}h-4" for u in range(0, 101, 20))
     + "".join(f"M{px(x / 2):.1f} {py(0):.1f}v4" for x in range(3)))
for u in range(0, 101, 20):
    text(px(0) - 7, py(u) + 4, u, "end")
for x in ("0", "0.5", "1"):
    text(px(float(x)), py(0) + 17, x)
text(px(0.5), py(0) + 36, f"position x (m)")
vtext(14, 160, f"temperature u (°C)")
text(162, 20, "one end fixed at 100 °C, three choices at the other")
for m, color, dash, name, dy in (
        (0.0, GREEN, "2 4", f"Neumann: u′ = 0 (insulated)", -8),
        (slope, BLUE, "", "Robin: air at 20 °C", 24),
        (TINF - T0, RED, "8 4", "Dirichlet: held at 20 °C", 0)):
    line([(px(0), py(T0)), (px(1), py(T0 + m))], color, 2.2, dash)
    if name.startswith("Dir"):
        text(px(0.03), py(34), "Dirichlet:", "start", color)
        text(px(0.03), py(26), "held at 20 °C", "start", color)
    else:
        text(px(1), py(T0 + m) + dy, name, "end", color)
out.append(f'<circle cx="{px(0):.1f}" cy="{py(T0):.1f}" r="4" fill="{INK}"/>')

# --- Right: three domains; a thick edge carries data ---
def box(x, y, w, h, sides, color, dash=""):
    path(f"M{x} {y}h{w}v{h}h{-w}z", INK, 0.8, "2 3")
    d = {"l": f"M{x} {y}v{h}", "r": f"M{x + w} {y}v{h}", "t": f"M{x} {y}h{w}", "b": f"M{x} {y + h}h{w}"}
    for s in sides:
        path(d[s], color, 4, dash)


X, BW, BH = 326, 88, 60
rows = [(36, "lrtb", GREEN, "elliptic (Laplace)", ["one condition on the", "whole closed edge"], "y"),
        (130, "lrb", BLUE, "parabolic (heat)", [f"u at t = 0, one", "condition at each end"], "t"),
        (224, "lrb", RED, "hyperbolic (wave)", ["u and ∂u/∂t at t = 0,", "one condition at each end"], "t")]
text(490, 20, "thick edges carry data")
for y, sides, color, name, lines, vert in rows:
    box(X + 14, y, BW, BH, sides, color)
    if vert == "t" and "wave" in name:
        path(f"M{X + 14} {y + BH + 6}h{BW}", color, 2.5)
    text(X + 14 + BW + 14, y + 16, name, "start", color, ' font-weight="bold"')
    for i, s in enumerate(lines):
        text(X + 14 + BW + 14, y + 35 + 16 * i, s, "start")
    text(X + 2, y + BH / 2 + 4, vert)
    if vert == "t":
        text(X + 14 + BW / 2, y + 16, "no data", extra=' font-size="11"')
text(X + 14 + BW / 2, 224 + BH + 24, "x")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

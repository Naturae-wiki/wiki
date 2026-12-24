"""A block sliding to rest under kinetic friction, mu_k = 0.25, for initial speeds of 5 and 10 m/s.

Top: speed against time. The slope is -mu_k g for both, and the area under each line is the
stopping distance. Bottom: the friction force, constant while the block slides, zero once it stops.
Used by content/mechanics/newtonian-dynamics/kinetic-friction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/kinetic-friction-stopping.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
G = 9.81
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def mu_k(rest):
    """Italic mu with subscript k, then an italic symbol back on the baseline."""
    return (f'{it("μ")}<tspan dy="4" font-size="11">k</tspan>'
            f'<tspan dy="-4" font-style="italic">{rest}</tspan>')


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def line(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")


MU = 0.25
T_MAX = 5.0
X0, X1 = 70, 630
VTOP, VBOT, V_MAX = 18, 178, 11.0
FTOP, FBOT, F_MAX = 208, 268, 0.35


def px(t):
    return X0 + t / T_MAX * (X1 - X0)


def vy(v):
    return VBOT - v / V_MAX * (VBOT - VTOP)


def fy(f):
    return FBOT - f / F_MAX * (FBOT - FTOP)


for v0, col, dash, fill in ((10, BLUE, "", "#e3eaef"), (5, RED, "8 4", "#ecd9d5")):
    t = v0 / (MU * G)
    line(f"M{X0} {VBOT}V{vy(v0):.1f}L{px(t):.1f} {VBOT}z", "none", 0, fill=fill)
    line(f"M{X0} {vy(v0):.1f}L{px(t):.1f} {VBOT}", col, 2.4, dash)
    line(f"M{X0} {fy(MU) + (3 if v0 == 5 else 0):.1f}H{px(t):.1f}", col, 2.4, dash)
    line(f"M{px(t):.1f} {vy(0):.1f}V{FBOT}", col, 1, "2 3")
    text(px(t) + 5, fy(0.12), f"stops at {t:.2f} s", "start", col)
text(px(0.12), vy(1.3), f"area = {25 / (2 * MU * G):.1f} m", "start", RED)
text(px(1.0), vy(3.5), f"whole area = {100 / (2 * MU * G):.1f} m", "start", BLUE)
text(px(1.75), vy(6.6), f'same slope, −{mu_k("g")} = −{MU * G:.2f} m/s²', "start")
line(f"M{X0} {VTOP}V{VBOT}H{X1}M{X0} {FTOP}V{FBOT}H{X1}"
     + "".join(f"M{px(t):.1f} {FBOT}v4M{px(t):.1f} {VBOT}v4" for t in range(6))
     + "".join(f"M{X0} {vy(v):.1f}h-4" for v in (0, 5, 10)) + f"M{X0} {fy(MU):.1f}h-4")
for t in range(6):
    text(px(t), FBOT + 17, t)
for v in (0, 5, 10):
    text(X0 - 8, vy(v) + 4, v, "end")
text(X0 - 8, fy(0) + 4, 0, "end")
text(X0 - 8, fy(MU) + 4, mu_k("N"), "end")
text((X0 + X1) / 2, FBOT + 35, f'time {it("t")} (s)')
text(0, 0, f'speed {it("v")} (m/s)', extra=' transform="translate(18 98) rotate(-90)"')
text(0, 0, "friction", extra=' transform="translate(18 238) rotate(-90)"')
save(660, 310)

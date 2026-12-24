"""How non-Newtonian fluids differ from Newtonian ones.

Left: stress against shear rate for power-law fluids tau = K * rate^n with n = 0.5, 1 and 1.7 and
for a fluid with a yield stress, in arbitrary units chosen so that the power laws meet at (1, 1).
Right: speed profiles of power-law fluids in a circular pipe at the same mean speed,
v / v_mean = (3n + 1)/(n + 1) * (1 - (r/R)^((n + 1)/n)).
Used by content/fluid-dynamics/complex-fluids-and-microfluidics/non-newtonian-fluids.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def line(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="2.3"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']

# --- Left: flow curves ---
X0, Y0, SX, SY = 40, 272, 125, 105
out.append(f'<path d="M{X0} 34V{Y0}H{X0 + 2 * SX}" stroke="{INK}"/>')
rates = [2 * (i / 40) ** 2 for i in range(41)]


def curve(fun, color, dash=""):
    pts = [(X0 + SX * g, Y0 - SY * fun(g)) for g in rates if fun(g) <= 2.2]
    out.append(line(pts, color, dash))


curve(lambda g: g ** .5, RED)
curve(lambda g: g, INK, "2 4")
curve(lambda g: g ** 1.7, BLUE, "9 4")
curve(lambda g: 1.25 + .3 * g, GREEN, "9 3 2 3")
out.append(text(X0 + 125, 18, "Flow curves"))
out.append(text(X0 + 62, 106, "yield stress", GREEN))
out.append(text(X0 + 1.44 * SX, 50, "thickening", BLUE, "end"))
out.append(text(X0 + 2 * SX + 6, 66, "Newtonian", INK, "start"))
out.append(text(X0 + 2 * SX + 6, Y0 - SY * 2 ** .5 + 5, "thinning", RED, "start"))
out.append(text(X0 + 125, Y0 + 22, "shear rate"))
out.append(f'<text transform="translate(26 {(Y0 + 34) / 2:.0f}) rotate(-90)" fill="{INK}" '
           f'text-anchor="middle">shear stress</text>')

# --- Right: profiles in a pipe, walls horizontal ---
XP, YC, RP, SV = 440, 150, 92, 78
out.append(text(XP + 95, 18, "Speed in a pipe, same flow rate"))
out.append(f'<path d="M{XP - 14} {YC - RP}h216M{XP - 14} {YC + RP}h216" stroke="{INK}" '
           f'stroke-width="3"/>')
out.append(f'<path d="M{XP} {YC - RP}v{2 * RP}" stroke="{INK}" stroke-width=".8"/>')
out.append(f'<path d="M{XP - 14} {YC}h216" stroke="{INK}" stroke-width=".8" stroke-dasharray="8 3 2 3"/>')
for n, color, dash in ((.2, RED, ""), (1, INK, "2 4"), (1.7, BLUE, "9 4")):
    pts = []
    for i in range(-24, 25):
        s = i / 24
        v = (3 * n + 1) / (n + 1) * (1 - abs(s) ** ((n + 1) / n))
        pts.append((XP + SV * v, YC - RP * s))
    out.append(line(pts, color, dash))
for k, (n, color, dash, name) in enumerate(((.2, RED, "", "thinning, n = 0.2"), (1, INK, "2 4", "Newtonian, n = 1"),
                                            (1.7, BLUE, "9 4", "thickening, n = 1.7"))):
    y = 262 + 19 * k
    out.append(line([(XP, y), (XP + 34, y)], color, dash))
    out.append(text(XP + 42, y + 5, name, color, "start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

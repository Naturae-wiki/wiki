"""Speed of a frictionless wagon that gains or loses sand at 500 kg/s, starting at 20 t and 5 m/s.

Loaded from above, sand arrives with no horizontal velocity and m v is constant. Leaking, sand
leaves with the velocity of the wagon and v is constant; keeping m v constant would be wrong.
Used by content/mechanics/newtonian-dynamics/variable-mass-systems.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/wagon-loading-leaking.py
"""
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def line(d, color=INK, w=1.5, dash="", fill="none"):
    """SVG path."""
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{style}/>')


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def poly(points):
    """Path through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)

M0, V0, RATE, T = 20.0, 5.0, 0.5, 20.0            # tonnes, m/s, tonnes per second, seconds
X0, X1, Y0, Y1 = 62, 450, 252, 22


def px(t):
    return X0 + t / T * (X1 - X0)


def py(v):
    return Y0 - v / 10.5 * (Y0 - Y1)


times = [T * i / 30 for i in range(31)]
for v in range(0, 11, 2):
    line(f"M{X0} {py(v):.1f}h-5")
    text(X0 - 9, py(v) + 4, v, INK, "end")
for t in range(0, 21, 5):
    line(f"M{px(t):.1f} {Y0}v5")
    text(px(t), Y0 + 19, t, INK, "middle")
line(f"M{X0} {Y1}V{Y0}H{X1}")
text((X0 + X1) / 2, Y0 + 42, "time (s)", INK, "middle")
text(0, 0, "speed of the wagon (m/s)", INK, "middle", f' transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
line(poly([(px(t), py(V0 * M0 / (M0 - RATE * t))) for t in times]), OCHRE, 2, "3 4")
line(poly([(px(0), py(V0)), (px(T), py(V0))]), BLUE, 2.5, "9 4")
line(poly([(px(t), py(V0 * M0 / (M0 + RATE * t))) for t in times]), RED, 2.5)
x = X1 + 10
text(x, py(10) + 2, "leaking, wrong:", OCHRE)
text(x, py(10) + 18, f"constant {it('mv')} would give 10", OCHRE)
text(x, py(5) - 4, "leaking: stays at 5.0", BLUE)
text(x, py(5) + 12, "(sand leaves at speed v)", BLUE)
text(x, py(10 / 3) + 6, "loading: falls to 3.3", RED)
text(x, py(10 / 3) + 22, "(sand arrives at rest)", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

"""Temperature reached by a gas compressed reversibly and adiabatically from 300 K.

T2 = 300 K * r**(gamma - 1), against the compression ratio r = V1/V2, for gamma = 5/3, 7/5 and 1.30.
Markers: air at the compression ratios of a typical petrol engine (10) and diesel engine (20).
Used by content/thermodynamics/first-law/adiabatic-process.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/first-law/adiabatic-compression-temperature.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def path(d, color=INK, width=1, dash="", fill="none", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dash}{extra}/>')


def curve(points, *style, **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style, **kw)


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def dot(x, y, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>')


def axes(x0, x1, y0, y1, xticks, yticks):
    """Axes with the corner at (x0, y0); ticks are (pixel, label) pairs."""
    path(f"M{x0} {y1}V{y0}H{x1}" + "".join(f"M{x:.1f} {y0}v4" for x, _ in xticks)
         + "".join(f"M{x0} {y:.1f}h-4" for y in (t[0] for t in yticks)))
    for x, s in xticks:
        text(x, y0 + 17, s, "middle")
    for y, s in yticks:
        text(x0 - 8, y + 4, s, "end")


L, R, T, B = 66, 520, 20, 265
T1 = 300


def px(r):
    return L + (r - 1) / 24 * (R - L)


def py(t):
    return B - t / 2700 * (B - T)


def temp(r, g):
    return T1 * r ** (g - 1)


axes(L, R, B, T, [(px(r), r) for r in (1, 5, 10, 15, 20, 25)], [(py(t), t) for t in range(0, 2501, 500)])
text((L + R) / 2, B + 38, f'compression ratio {it("r")} = {it("V")}₁/{it("V")}₂', "middle")
vtext(16, (T + B) / 2, f'final temperature {it("T")}₂ (K)')
for g, color, dash, name in ((5 / 3, RED, "8 4", "5/3 (argon)"), (1.4, BLUE, "", "1.40 (air)"), (1.3, GREEN, "2 4", "1.30")):
    curve([(px(1 + 24 * (i / 40) ** 1.5), py(temp(1 + 24 * (i / 40) ** 1.5, g))) for i in range(41)], color, 2.2, dash)
    text(R + 6, py(temp(25, g)) + 4, f'{it("γ")} = {name}', color=color)
path(f"M{px(1)} {py(T1):.1f}H{R}", INK, 1.2, "10 3 2 3")
text(R + 6, py(T1) + 4, "isothermal")
for r, name in ((10, "petrol"), (20, "diesel")):
    t = temp(r, 1.4)
    dot(px(r), py(t), BLUE)
    text(px(r), py(t) - 11, f"{name}: {t:.0f} K", "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

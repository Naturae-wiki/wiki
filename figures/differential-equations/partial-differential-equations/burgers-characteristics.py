"""Characteristics of the inviscid Burgers equation u_t + u u_x = 0 with u(x,0) = U (1 - tanh(x/l)).

U = 1 m/s and l = 2 m, so the profile breaks at t = l/U = 2 s at x = 2 m. Left: characteristics,
stopped where they run into the shock x = U t. Right: the profile at 0, 1 and 2 s.
Used by content/differential-equations/partial-differential-equations/method-of-characteristics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/partial-differential-equations/burgers-characteristics.py
"""
from math import atan2, cos, sin, tanh
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def path(d, color=INK, width=1, dash="", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash}{extra}/>')


def curve(points, *style, **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style, **kw)


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    a = atan2(y1 - y0, x1 - x0)
    head = "".join(f"M{x1:.1f} {y1:.1f}L{x1 - 7 * cos(a + s):.1f} {y1 - 7 * sin(a + s):.1f}" for s in (-0.45, 0.45))
    path(f"M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}{head}", color, width)


U, ELL = 1.0, 2.0


def u0(x):
    return U * (1 - tanh(x / ELL))


def hit(x0):
    """Time at which the characteristic from x0 meets the shock x = U t (none for x0 = 0)."""
    return -x0 / (u0(x0) - U)


L, R, T, B = 46, 316, 36, 250


def px(x):
    return L + (x + 6) / 16 * (R - L)


def py(t):
    return B - t / 5 * (B - T)


path(f"M{L} {T}V{B}H{R}" + "".join(f"M{px(x):.1f} {B}v4" for x in range(-6, 11, 2))
     + "".join(f"M{L} {py(t):.1f}h-4" for t in range(6)))
for i in range(-12, 21):
    x0 = i / 2 + 1e-9
    t1 = min(5.0, hit(x0)) if i else 2.0
    if u0(x0) > 0 and px(x0 + u0(x0) * t1) > R:
        t1 = (10 - x0) / u0(x0)
    path(f"M{px(x0):.1f} {B}L{px(x0 + u0(x0) * t1):.1f} {py(t1):.1f}", BLUE, 1)
path(f"M{px(2):.1f} {py(2):.1f}L{px(5):.1f} {py(5):.1f}", RED, 3.5)
out.append(f'<circle cx="{px(2):.1f}" cy="{py(2):.1f}" r="4.5" fill="{RED}"/>')
for x in range(-6, 11, 2):
    text(px(x), B + 17, str(x).replace("-", "−"), "middle")
for t in range(6):
    text(L - 7, py(t) + 4, t, "end")
text((L + R) / 2, B + 36, f"position {it('x')} (m)", "middle")
vtext(18, 143, f"time {it('t')} (s)")
text(px(5), T - 8, "shock", "middle", RED)

A, Z = 390, 640


def qx(x):
    return A + (x + 6) / 16 * (Z - A)


def qy(u):
    return B - u / 2.2 * (B - T)


path(f"M{A} {T}V{B}H{Z}" + "".join(f"M{qx(x):.1f} {B}v4" for x in range(-6, 11, 2))
     + "".join(f"M{A} {qy(u):.1f}h-4" for u in (0, 1, 2)))
for t, color, dash in ((0, INK, ""), (1, OCHRE, "7 4"), (2, RED, "2 3")):
    pts = [(x0 / 4 + u0(x0 / 4) * t, u0(x0 / 4)) for x0 in range(-40, 41)]
    curve([(qx(x), qy(u)) for x, u in pts if -6 <= x <= 10], color, 2, dash)
for x in range(-6, 11, 2):
    text(qx(x), B + 17, str(x).replace("-", "−"), "middle")
for u in (0, 1, 2):
    text(A - 7, qy(u) + 4, u, "end")
text((A + Z) / 2, B + 36, f"position {it('x')} (m)", "middle")
vtext(364, 143, f"{it('u')} (m/s)")
for k, (t, color, dash) in enumerate(((0, INK, ""), (1, OCHRE, "7 4"), (2, RED, "2 3"))):
    path(f"M546 {52 + 18 * k}h30", color, 2, dash)
    text(582, 56 + 18 * k, f"{it('t')} = {t} s")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

"""Two sides of the Doppler effect.

Left: frequency heard by a bystander against the time of hearing, for a 700 Hz siren on a car at
25 m/s passing at 5 m and at 50 m. Right: wavefronts of a source moving at twice the wave speed
and the Mach cone that touches them all.
Used by content/mechanics/mechanical-waves/doppler-effect.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/mechanical-waves/doppler-pass-by.py
"""
from math import asin, cos, hypot, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    """Italic symbol with a subscript."""
    return (f'{it(s)}<tspan font-size="9" dy="3">{i}</tspan><tspan dy="-3">\u200b</tspan>')


def text(x, y, s, color=INK, anchor="start"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(pts, color=INK, width=2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 7 * ux, y1 - 7 * uy
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 3.5 * uy:.1f} {by + 3.5 * ux:.1f}'
               f'L{bx + 3.5 * uy:.1f} {by - 3.5 * ux:.1f}Z" fill="{color}"/>')


C, VS, F = 343.0, 25.0, 700.0
X0, Y0, PW, PH = 48, 248, 270, 200


def heard(te, d):
    """Time of hearing and frequency for sound emitted at te, closest distance d."""
    x = VS * te
    r = hypot(x, d)
    return te + r / C, F / (1 + VS / C * x / r)


def px(t):
    return X0 + PW * (t + 6) / 12


def py(f):
    return Y0 - PH * (f - 640) / 130


path(f"M{X0} {Y0 - PH}V{Y0}H{X0 + PW}")
for t in (-6, -3, 0, 3, 6):
    path(f"M{px(t):.1f} {Y0}v4")
    text(px(t), Y0 + 17, str(t).replace("-", "−"), INK, "middle")
for f in (650, 700, 750):
    path(f"M{X0} {py(f):.1f}h-4")
    text(X0 - 7, py(f) + 4, str(f), INK, "end")
text(X0 + PW / 2, Y0 + 36, "time of hearing / s", INK, "middle")
text(10, 34, "frequency heard / Hz")
for f in (F * C / (C - VS), F, F * C / (C + VS)):
    path(f"M{X0} {py(f):.1f}h{PW}", INK, 0.7, "2 4")
text(px(6), py(F * C / (C - VS)) - 6, "755 Hz: head-on approach", INK, "end")
text(px(-6) + 5, py(F * C / (C + VS)) - 6, "652 Hz: receding")
for d, color, dash in ((5, RED, ""), (50, BLUE, "7 4")):
    pts = [heard(i / 20, d) for i in range(-130, 125)]
    pts = [p for k, p in enumerate(pts) if -6 <= p[0] <= 6 and (abs(p[0]) < 1.2 or k % 5 == 0)]
    curve([(px(t), py(f)) for t, f in pts], color, 2, dash)
text(px(0.55), py(716), "passes at 5 m", RED)
text(px(-5.7), py(722), "passes at 50 m", BLUE)

# --- Right: Mach cone, source at twice the wave speed ---
SX, SY, U, M = 632, 140, 25, 2.0      # apex, pixels travelled by the wave per unit time, Mach number
for k in range(2, 5):
    out.append(f'<circle cx="{SX - M * U * k:.0f}" cy="{SY}" r="{U * k}" fill="none" stroke="{BLUE}"/>')
    out.append(f'<circle cx="{SX - M * U * k:.0f}" cy="{SY}" r="2" fill="{BLUE}"/>')
th = asin(1 / M)
for s in (-1, 1):
    path(f"M{SX} {SY}L{SX - 232 * cos(th):.1f} {SY + s * 232 * sin(th):.1f}", RED, 2)
path(f"M{SX} {SY}H{SX - 200}", INK, 0.7, "3 3")
k = 4
tx, ty = SX - M * U * k + U * k * sin(th), SY + U * k * cos(th)
path(f"M{SX - M * U * k:.0f} {SY}L{tx:.1f} {ty:.1f}", GREEN, 1.6, "6 3")
out.append(f'<circle cx="{SX}" cy="{SY}" r="5" fill="{RED}"/>')
path(f"M{SX - 44} {SY}A44 44 0 0 1 {SX - 44 * cos(th):.1f} {SY - 44 * sin(th):.1f}", INK, 1)
text(SX - 31, SY - 4, it("θ"), INK, "middle")
text(SX - 196, SY + 50, it("vt"), GREEN)
text(SX - 125, SY + 16, f'{sub("v", "s")}{it("t")}', INK, "middle")
text(SX - 100, 34, "Mach cone", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

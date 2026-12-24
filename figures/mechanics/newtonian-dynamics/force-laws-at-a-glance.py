"""Four force laws, each against the variable it depends on.
Used by content/mechanics/newtonian-dynamics/forces-in-mechanics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/force-laws-at-a-glance.py
"""
from math import atan2, cos, degrees, exp, hypot, log10, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def svg(w, h):
    """Wrap everything drawn so far and write it next to this script."""
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
            f'stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")


def path(d, color=INK, width=1, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def poly(pts, color=INK, width=2, dash="", close=False):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else ""), color, width, dash)


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, dash=""):
    a = atan2(y1 - y0, x1 - x0)
    path(f"M{x0:.1f} {y0:.1f}L{x1 - 7 * cos(a):.1f} {y1 - 7 * sin(a):.1f}", color, width, dash)
    tips = [(x1, y1)] + [(x1 - 10 * cos(a + s), y1 - 10 * sin(a + s)) for s in (0.4, -0.4)]
    out.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in tips) + f'" fill="{color}"/>')


def text(x, y, s, color=INK, anchor="start", size=12, rot=0):
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{turn}>{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    return f'{it(s)}<tspan dy="3" font-size="11">{i}</tspan><tspan dy="-3">\u200b</tspan>'


W, H = 142, 150             # size of each panel
YM = 135                    # pixel row of zero force


def panel(i, title, xlabel, mark=""):
    c = 90 + i * 160
    path(f"M{c - W / 2:.0f} {YM}H{c + W / 2:.0f}M{c} {YM + H / 2:.0f}V{YM - H / 2:.0f}", INK, 0.9)
    text(c, 34, title, anchor="middle", size=13)
    text(c, 234, xlabel, anchor="middle", size=11)
    text(c + 6, YM - H / 2 + 6, "force", size=11)
    return c


c = panel(0, "weight", "height above the ground")
path(f"M{c - W / 2 + 4:.0f} {YM + 40}H{c + W / 2 - 4:.0f}", BLUE, 2.6)
text(c + 6, YM + 57, f"−{it('mg')}", BLUE)
c = panel(1, "spring", f"extension {it('x')}")
poly([(c - 62, YM - 56), (c + 62, YM + 56)], BLUE, 2.6)
text(c + 18, YM + 60, f"−{it('kx')}", BLUE, anchor="middle")
c = panel(2, "dry friction", f"sliding velocity {it('v')}")
path(f"M{c - 66} {YM - 36}H{c}M{c} {YM + 36}H{c + 66}", BLUE, 2.6)
path(f"M{c} {YM - 50}V{YM + 50}", RED, 4, "3 2")
text(c - 38, YM - 43, f"+{it('μ')}<tspan dy='3' font-size='11'>k</tspan><tspan dy='-3' font-style='italic'>N</tspan>", BLUE, anchor="middle")
text(c + 38, YM + 52, f"−{it('μ')}<tspan dy='3' font-size='11'>k</tspan><tspan dy='-3' font-style='italic'>N</tspan>", BLUE, anchor="middle")
text(c - 8, YM + 24, "static:", RED, anchor="end", size=11)
text(c - 8, YM + 38, "any value", RED, anchor="end", size=11)
text(c - 8, YM + 52, f"up to ±{it('μ')}<tspan dy='3'>s</tspan><tspan dy='-3' font-style='italic'>N</tspan>", RED, anchor="end", size=11)
c = panel(3, "drag", f"velocity in the fluid {it('v')}")
poly([(c - 64, YM - 32), (c + 64, YM + 32)], GREEN, 2.2, "7 4")
poly([(c + 64 * u / 10, YM + (1 if u > 0 else -1) * 62 * (u / 10) ** 2) for u in range(-10, 11)], BLUE, 2.4)
text(c - 42, YM - 5, "linear", GREEN, anchor="middle", size=11)
text(c + 6, YM + 75, "quadratic", BLUE, size=11)
svg(660, 246)

"""Left: a twisted wire; a line drawn along it becomes a helix, tilted by the shear angle.
Right: a torsion balance of the Cavendish type seen from above (not to scale).
Used by content/mechanics/oscillations/torsion-pendulum.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/torsion-wire-and-cavendish.py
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


# --- Left: wire (drawn very thick) and disc ---
CX, TOP, BOT, RW = 150, 48, 215, 24
TW = radians(75)            # twist of the lower end
path(f"M{CX - 55} {TOP}H{CX + 55}", INK, 3)
path("".join(f"M{x} {TOP}l7 -9" for x in range(CX - 52, CX + 50, 12)), INK, 0.8)
path(f"M{CX - RW} {TOP}V{BOT}M{CX + RW} {TOP}V{BOT}", INK, 1.4)
path(f"M{CX} {TOP}V{BOT}", INK, 1.1, "5 4")
poly([(CX + RW * sin(TW * i / 24), TOP + (BOT - TOP) * i / 24) for i in range(25)], RED, 2.4)
out.append(f'<ellipse cx="{CX}" cy="{BOT + 28}" rx="92" ry="17" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
path(f"M{CX - 92} {BOT + 10}V{BOT + 28}M{CX + 92} {BOT + 10}V{BOT + 28}", INK, 1.4)
out.append(f'<ellipse cx="{CX}" cy="{BOT + 10}" rx="92" ry="17" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
ex, ey = 80, 14
path(f"M{CX} {BOT + 10}V{BOT + 10 + ey}", INK, 1.1, "5 4")
path(f"M{CX} {BOT + 10}L{CX + ex * sin(TW):.1f} {BOT + 10 + ey * cos(TW):.1f}", RED, 2.2)
text(CX + 8, BOT + 24, it("θ"), RED, size=13)
path(f"M{CX - 50} {TOP + 2}V{BOT - 2}M{CX - 54} {TOP + 8}l4 -6l4 6M{CX - 54} {BOT - 8}l4 6l4 -6", INK, 0.9)
text(CX - 66, 135, it("ℓ"), size=14)
path(f"M{CX} {TOP + 14}H{CX + RW}", BLUE, 1.4)
text(CX + 7, TOP + 11, it("a"), BLUE, size=13)
text(CX + 34, 120, "line drawn on the", RED, size=11)
text(CX + 34, 134, "wire, tilted by the", RED, size=11)
text(CX + 34, 148, f"shear angle {it('aθ')}/{it('ℓ')}", RED, size=11)
text(CX, 285, "twisted wire and disc", anchor="middle")

# --- Right: balance from above ---
MX, MY, HB = 480, 145, 112
AN = radians(9)
path(f"M{MX - HB} {MY}H{MX + HB}", INK, 1.1, "5 4")
bx, by = HB * cos(AN), HB * sin(AN)
path(f"M{MX - bx:.1f} {MY - by:.1f}L{MX + bx:.1f} {MY + by:.1f}", INK, 3)
for s in (1, -1):
    x, y = MX + s * bx, MY + s * by
    cx, cy = MX + s * HB, MY + s * 84
    out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="30" fill="#e9e4dc" stroke="{INK}" stroke-width="1.4"/>')
    text(cx, cy + 5, it("M"), anchor="middle", size=14)
    dot(x, y, 8, BLUE)
    arrow(x, y + s * 8, x, y + s * 32, RED, 2.2)
text(MX + bx + 13, MY + by + 5, it("m"), BLUE, size=14)
text(MX - bx - 24, MY - by + 5, it("m"), BLUE, size=14)
text(MX + bx - 20, MY + by + 27, it("F"), RED, size=14)
text(MX - bx + 11, MY - by - 18, it("F"), RED, size=14)
dot(MX, MY, 4, INK)
text(MX - 4, MY - 12, "wire (end on)", anchor="middle", size=11)
poly([(MX + 72 * cos(AN * i / 6), MY + 72 * sin(AN * i / 6)) for i in range(7)], INK, 1.1)
text(MX + 56, MY + 24, it("θ"), size=14, anchor="middle")
text(MX, 285, "torsion balance from above", anchor="middle")
svg(660, 298)

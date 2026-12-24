"""A block on a slope and the friction cone, for three slope angles and mu_s = 0.5.

The surface can push on the block with any force whose direction lies within the angle
arctan(mu_s) of the normal. To hold the block it must supply a force opposite to the weight,
which is possible as long as the vertical lies inside the cone.
Used by content/mechanics/newtonian-dynamics/static-friction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/friction-cone.py
"""
from math import atan2, cos, radians, sin, tan
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def line(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def arrow(x0, y0, x1, y1, color=INK, width=2.2, dash="", head=9):
    """Arrow from (x0, y0) to its tip (x1, y1), in pixels."""
    a = atan2(y1 - y0, x1 - x0)
    bx, by = x1 - head * cos(a), y1 - head * sin(a)
    line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width, dash)
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (
        (x1, y1), (bx - 4 * sin(a), by + 4 * cos(a)), (bx + 4 * sin(a), by - 4 * cos(a))))
    out.append(f'<polygon points="{pts}" fill="{color}"/>')


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")


MU = 0.5
PHI = atan2(MU, 1)
CASES = [(radians(15), "15°: rests"), (PHI, "26.6°: about to slide"), (radians(35), "35°: slides")]
YP = 166

for i, (th, title) in enumerate(CASES):
    xc = 112 + 218 * i

    def at(along, up):
        """Point at distances along the slope (uphill) and along its normal, from the contact."""
        return (xc + along * cos(th) - up * sin(th), YP - along * sin(th) - up * cos(th))

    def path(pts):
        return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in (at(*p) for p in pts))

    text(xc, 20, title)
    # cone, drawn first
    side = 118
    a, b = at(side * sin(PHI), side * cos(PHI)), at(-side * sin(PHI), side * cos(PHI))
    line(f"M{xc} {YP}L{a[0]:.1f} {a[1]:.1f}A{side} {side} 0 0 0 {b[0]:.1f} {b[1]:.1f}z",
         OCHRE, 1.2, "5 3", "#f1e4cd")
    line(path([(-20, 0), (20, 0), (20, 30), (-20, 30)]) + "z", INK, 1.2, fill="none")
    lo, hi = at(-100, 0), at(92, 0)
    line(f"M{lo[0]:.1f} {lo[1]:.1f}L{hi[0]:.1f} {hi[1]:.1f}", INK, 2)
    line(f"M{lo[0]:.1f} {lo[1]:.1f}h86", INK, 1)
    r = 46
    line(f"M{lo[0] + r:.1f} {lo[1]:.1f}A{r} {r} 0 0 0 {lo[0] + r * cos(th):.1f} "
         f"{lo[1] - r * sin(th):.1f}")
    text(lo[0] + 70, lo[1] - 70 * tan(th / 2) + 5, it("θ"), "start")
    n = at(0, 128)
    line(f"M{xc} {YP}L{n[0]:.1f} {n[1]:.1f}", BLUE, 1.2, "2 3")
    text(n[0] - 4, n[1] + 2, "normal", "end", BLUE)
    arrow(xc, YP, xc, YP + 80, RED)
    text(xc + 8, YP + 72, it("mg"), "start", RED)
    # force needed to hold the block: vertical, equal to the weight
    held = th <= PHI + 1e-9
    arrow(xc, YP, xc, YP - 80, GREEN if held else INK, 2.4, "" if held else "3 3")
text(330, 278, "shaded: directions in which the surface can push; "
     "upward arrow: push needed to balance the weight", extra=' font-size="11.5"')
save(660, 290)

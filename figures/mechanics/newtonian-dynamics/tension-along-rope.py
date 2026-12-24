"""Tension along a rope that pulls a 10 kg block over a frictionless floor at 1.5 m/s^2.

For a massless rope the tension is the same everywhere; for a 2 kg rope it grows linearly from
M a at the block to (M + m) a at the pulled end, because each point must also accelerate the rope
behind it.
Used by content/mechanics/newtonian-dynamics/tension.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/tension-along-rope.py
"""
from math import atan2, cos, sin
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


M, MR, A, L = 10.0, 2.0, 1.5, 4.0
X0, X1 = 170, 580
Y0, Y1 = 258, 112
T_LO, T_HI = 14.0, 19.0


def px(s):
    return X0 + s / L * (X1 - X0)


def py(t):
    return Y0 - (t - T_LO) / (T_HI - T_LO) * (Y0 - Y1)


# the situation, above the plot
line(f"M40 74H{X1 + 60}", INK, 1.6)
line(f"M{X0 - 80} 30h80v44h-80z", INK, 1.2, fill="#e8e0d5")
text(X0 - 40, 56, "10 kg")
line(f"M{X0} 52H{X1}", OCHRE, 4)
arrow(X1, 52, X1 + 54, 52, RED, 2.4)
text(X1 + 28, 42, "pull", "middle", RED)
arrow(X0 - 76, 18, X0 - 20, 18, GREEN, 2, "4 3")
text(X0 - 12, 22, f'{it("a")} = {A} m/s²', "start", GREEN)
cut = px(2.5)
line(f"M{cut:.1f} 38v28", INK, 1.4)
text(cut - 8, 42, f'{it("T")} here pulls this part and the block', "end")
line(f"M{cut:.1f} 70V{Y0}", INK, 1, "2 4")

# the tension
line(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(s):.1f} {Y0}v4" for s in range(5))
     + "".join(f"M{X0} {py(t):.1f}h-4" for t in range(14, 20)))
for s in range(5):
    text(px(s), Y0 + 17, s)
for t in range(14, 20):
    text(X0 - 8, py(t) + 4, t, "end")
text((X0 + X1) / 2, Y0 + 36, f'distance {it("s")} from the block (m)')
text(0, 0, f'tension {it("T")} (N)', extra=f' transform="translate({X0 - 42} {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
line(f"M{X0} {py(M * A):.1f}H{X1}", BLUE, 2.4, "8 4")
line(f"M{X0} {py(M * A):.1f}L{X1} {py((M + MR) * A):.1f}", RED, 2.4)
text(px(1.1), py(16.75), "rope of 2 kg", "middle", RED)
text(px(3.2), py(15) + 17, "massless rope", "middle", BLUE)
text(X1 + 8, py(18) + 4, f"{(M + MR) * A:.0f} N", "start", RED)
text(X1 + 8, py(15) + 4, f"{M * A:.0f} N", "start", BLUE)
tc = (M + MR * 2.5 / L) * A
out.append(f'<circle cx="{cut:.1f}" cy="{py(tc):.1f}" r="4" fill="{INK}"/>')
save(660, 304)

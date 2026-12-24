"""Forces on a 60 kg person standing on a scale in an elevator, for four accelerations.

The weight mg is the same in all four cases; the normal force N = m(g + a), which the scale
reads, is not. Both arrows are drawn to the same scale.
Used by content/mechanics/newtonian-dynamics/weight.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/apparent-weight-elevator.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
G = 9.81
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


M = 60.0
CASES = [(1.5, "speeding up, going up"), (0.0, "steady speed, or at rest"),
         (-1.5, "slowing down, going up"), (-G, "free fall")]
SCALE = 0.125  # pixels per newton
FLOOR, TOP = 238, 62

for i, (a, title) in enumerate(CASES):
    xc = 84 + 164 * i
    n = M * (G + a)
    text(xc, 20, title, extra=' font-size="11.5"')
    label = f"= {a:+.2f}".replace("-", "−") if a == -G else f"= {a:+.1f}".replace("-", "−")
    text(xc, 40, f'{it("a")} {label if a else "= 0"} m/s²')
    line(f"M{xc - 56} {TOP}h112V{FLOOR}h-112z", INK, 1.6)
    line(f"M{xc} {TOP}V48", INK, 1.6 if a != -G else 0)
    # scale and person
    line(f"M{xc - 24} {FLOOR - 8}h48v8h-48z", INK, 1, fill="#e8e0d5")
    lift = 0 if a != -G else 10  # no contact force: drawn just off the scale
    feet = FLOOR - 8 - lift
    out.append(f'<circle cx="{xc}" cy="{feet - 92}" r="11" fill="#e8e0d5" stroke="{INK}"/>')
    line(f"M{xc - 11} {feet - 78}h22v44h-3v34h-7v-30h-2v30h-7v-34h-3z", INK, 1, fill="#e8e0d5")
    y0 = feet - 78
    arrow(xc - 5, y0, xc - 5, y0 + M * G * SCALE, RED)
    text(xc - 11, y0 + 60, it("mg"), "end", RED)
    if n > 1:
        arrow(xc + 5, y0, xc + 5, y0 - n * SCALE, BLUE)
        text(xc + 19, y0 - 40, it("N"), "start", BLUE)
    if a:
        ya = 170 if a > 0 else 130
        arrow(xc + 43, ya, xc + 43, ya - a * (24 if a != -G else 6), GREEN, 2, "4 3")
        text(xc + 33, 154, it("a"), "middle", GREEN)
    text(xc, FLOOR + 20, f'{it("N")} = {n:.0f} N')
    text(xc, FLOOR + 37, f'scale: {n / G:.1f} kg')
save(660, 286)

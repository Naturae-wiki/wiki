"""The same 0.50 kg load on one spring, on two equal springs in parallel and on two in series.

Each spring has k = 122.6 N/m and natural length 10 cm. All lengths are drawn to scale, so the
extensions 4, 2 and 8 cm can be compared directly.
Used by content/mechanics/newtonian-dynamics/spring-force.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/springs-series-parallel.py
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


K = 0.50 * G / 0.040
LOAD = 0.50 * G
CM = 9.0       # pixels per centimetre
L0 = 10.0      # natural length, cm
TOP = 44


def spring(x, y, cm, color):
    """Zigzag spring hanging from (x, y), of length cm; returns the row of its lower end."""
    length, coils, lead = cm * CM, 9, 7
    step = (length - 2 * lead) / (2 * coils)
    d = f"M{x} {y:.1f}v{lead}l8 {step / 2:.2f}"
    for i in range(2 * coils - 1):
        d += f"l{-16 if i % 2 == 0 else 16} {step:.2f}"
    d += f"l{8 if (2 * coils - 1) % 2 else -8} {step / 2:.2f}v{lead}"
    line(d, color, 1.6)
    return y + length


def mass(x, y, w=34):
    line(f"M{x - w / 2} {y:.1f}h{w}v26h{-w}z", INK, 1.2, fill="#e8e0d5")
    text(x, y + 17, "0.50 kg", extra=' font-size="11"') if w > 50 else None


def extension(x, natural, end, label, color):
    line(f"M{x - 38} {natural:.1f}h76", INK, 1, "4 3")
    arrow(x + 34, natural, x + 34, end, color, 2, head=7)
    text(x + 41, (natural + end) / 2 + 4, label, "start", color)


line(f"M20 {TOP}H640", INK, 4)
y0 = TOP + L0 * CM
# unloaded
x = 80
spring(x, TOP, L0, INK)
text(x, 24, "no load")
text(x + 16, TOP + 48, "10 cm", "start")
# one spring
x = 215
ext = LOAD / K * 100
end = spring(x, TOP, L0 + ext, BLUE)
mass(x, end, 56)
extension(x, y0, end, f"{ext:.1f} cm", BLUE)
text(x, 24, f'one spring: {it("k")}')
# parallel
x = 375
ext = LOAD / (2 * K) * 100
for dx in (-18, 18):
    end = spring(x + dx, TOP, L0 + ext, RED)
line(f"M{x - 24} {end:.1f}h48", INK, 3)
mass(x, end, 56)
extension(x, y0, end, f"{ext:.1f} cm", RED)
text(x, 24, f'parallel: 2{it("k")}')
# series
x = 545
mid = spring(x, TOP, L0 + LOAD / K * 100, GREEN)
out.append(f'<circle cx="{x}" cy="{mid:.1f}" r="3" fill="{INK}"/>')
end = spring(x, mid, L0 + LOAD / K * 100, GREEN)
mass(x, end, 56)
extension(x, TOP + 2 * L0 * CM, end, f"{2 * LOAD / K * 100:.1f} cm", GREEN)
text(x, 24, f'series: {it("k")}/2')
text(200, 268, "dashed: position of the lower end without load")
save(660, 344)

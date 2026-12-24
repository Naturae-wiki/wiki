"""One mole of diatomic ideal gas at 300 K doubling its volume in three ways: free, reversible
isothermal, reversible adiabatic. Left: p-V diagram. Right: work, heat and energy change.
Used by content/thermodynamics/first-law/free-expansion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/first-law/free-versus-reversible-expansion.py
"""
from math import hypot, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def rect(x, y, w, h, fill="none", color=INK, extra=""):
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{color}"{extra}/>')


def arrow(x1, y1, x2, y2, color=INK, width=2.5, extra=""):
    """Straight arrow with a filled head."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width, extra)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 5 * uy:.1f},{by + 5 * ux:.1f} '
               f'{bx + 5 * uy:.1f},{by - 5 * ux:.1f}" fill="{color}"/>')


def num(v, d=0):
    """Number with an explicit sign (a true minus)."""
    return "0" if abs(v) < 0.5 * 10 ** -d else ("+" if v > 0 else "−") + f"{abs(v):.{d}f}"


BOLD = ' font-weight="bold"'

R, T1, CV = 8.314, 300.0, 2.5 * 8.314
V1, V2 = 10.0, 20.0                 # litres
P1 = R * T1 / V1 / 100              # bar
Y0, Y1 = 238, 34


def px(v):
    return 48 + (v - 7) / 15 * 250


def py(p):
    return Y0 - p / 2.8 * (Y0 - Y1)


path(f"M48 {Y1}V{Y0}H300")
for v in (10, 15, 20):
    path(f"M{px(v):.1f} {Y0}v4")
    text(px(v), Y0 + 18, v)
for p in (0, 1, 2):
    path(f"M48 {py(p):.1f}h-4")
    text(38, py(p) + 4, p, anchor="end")
text(174, Y0 + 40, "volume (L)")
text(0, 0, "pressure (bar)", extra=f' transform="translate(14 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
for k, color, dash in ((1.0, BLUE, ""), (1.4, RED, ' stroke-dasharray="7 4"')):
    pts = [(V1 + i * 0.5, P1 * (V1 / (V1 + i * 0.5)) ** k) for i in range(21)]
    path("M" + "L".join(f"{px(v):.1f} {py(p):.1f}" for v, p in pts), color, 2.2, dash)
for v, p, name in ((V1, P1, "start"), (V2, P1 / 2, "end")):
    out.append(f'<circle cx="{px(v):.1f}" cy="{py(p):.1f}" r="5"/>')
    text(px(v) + (0 if name == "start" else 8), py(p) - 10, name)
text(px(15.2), py(1.95), "isothermal", BLUE, "start")
text(px(12.6), py(0.98), "adiabatic", RED, "end")
text(174, 20, "free expansion: only the two dots", GREEN)

w_iso, w_ad = R * T1 * log(2), CV * T1 * (1 - 2 ** -0.4)
B0, SC = 138, 92 / 1800
for x, name, color, fill, (w, q, du) in (
        (375, "free", GREEN, ".25", (0, 0, 0)), (480, "isothermal", BLUE, ".8", (w_iso, w_iso, 0)),
        (585, "adiabatic", RED, ".5", (w_ad, 0, -w_ad))):
    text(x, 20, name, color, extra=BOLD)
    path(f"M{x - 46} {B0}h92")
    for dx, sym, e in ((-30, "W", w), (0, "Q", q), (30, "ΔU", du)):
        if abs(e) > 1:
            rect(x + dx - 12, min(B0, B0 - e * SC), 24, abs(e) * SC, color, extra=f' fill-opacity="{fill}"')
        else:
            text(x + dx, B0 - 5, "0")
        text(x + dx, B0 + (16 if e >= -1 else -6), sym)
    big = max(w, q)
    if big:
        text(x, B0 - big * SC - 7, f"{big:.0f} J")
    if du:
        text(x + 30, B0 - du * SC + 15, f"{num(du)} J")
ds = R * log(2)
text(480, 262, "entropy change of gas and surroundings together (J/K)")
for x, s in ((375, num(ds, 2)), (480, "0"), (585, "0")):
    text(x, 282, s, extra=BOLD)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

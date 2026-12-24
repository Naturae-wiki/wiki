"""Heat, energy change and work in the four basic processes, for one mole of monatomic ideal gas
starting at 300 K and 100 kPa: heated to 450 K (first two) or expanded to 1.5 times the volume.
Used by content/thermodynamics/first-law/ideal-gas-processes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/first-law/four-processes-ledger.py
"""
from math import hypot, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 270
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

R, T1 = 8.314, 300.0
CV, G = 1.5 * R, 5 / 3
T2, X = 450.0, 1.5                   # final temperature; volume ratio
q_iso = R * T1 * log(X)
du_ad = CV * T1 * (X ** (1 - G) - 1)
CASES = [("isochoric", "300 → 450 K", CV * (T2 - T1), 0.0),
         ("isobaric", "300 → 450 K", (CV + R) * (T2 - T1), R * (T2 - T1)),
         ("isothermal", "300 K throughout", q_iso, q_iso),
         ("adiabatic", f"300 → {T1 + du_ad / CV:.0f} K", 0.0, -du_ad)]
B0, SC = 180, 118 / 3200


def y(e):
    return B0 - e * SC


for e in range(-1000, 3001, 1000):
    path(f"M56 {y(e):.1f}H650", INK, 0.8, "" if e == 0 else ' stroke-opacity=".18"')
    text(50, y(e) + 4, "0" if e == 0 else f"{e // 1000}".replace("-", "−"), anchor="end")
text(0, 0, "energy (kJ)", extra=' transform="translate(16 140) rotate(-90)"')
for i, (name, temps, q, w) in enumerate(CASES):
    x = 130 + 148 * i
    text(x, 18, name, extra=BOLD)
    text(x, 34, temps, extra=' font-size="11"')
    for dx, sym, e, color, op in ((-42, "Q", q, RED, ".85"), (0, "ΔU", q - w, OCHRE, ".35"), (42, "W", w, BLUE, ".6")):
        if abs(e) > 1:
            rect(x + dx - 16, min(y(0), y(e)), 32, abs(e) * SC, color, extra=f' fill-opacity="{op}"')
        text(x + dx, y(e) + (-5 if e > -1 else 15), "0" if abs(e) < 1 else f"{abs(e) / 1000:.2f}" if e > 0 else f"−{-e / 1000:.2f}",
             extra=' font-size="11"')
        text(x + dx, 250, sym, color, extra=BOLD)
    if i:
        path(f"M{x - 74} 10V256", INK, 1, ' stroke-opacity=".3" stroke-dasharray="3 3"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

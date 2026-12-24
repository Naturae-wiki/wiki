"""Two reversible paths between the same states: different heats, same integral of dQ/T.

1 mol of a monatomic ideal gas from (300 K, V) to (600 K, 2V). Path a: isobaric heating.
Path b: isothermal expansion, then heating at constant volume.
Used by content/thermodynamics/second-law/entropy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/entropy-path-independence.py
"""
from math import log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 285
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


R = 8.314
CV, CP = 1.5 * R, 2.5 * R
T1, T2 = 300.0, 600.0
QA = [(CP * (t - T1) / 1000, CP * log(t / T1)) for t in range(300, 601, 20)]           # kJ, J/K
Q_ISO, S_ISO = R * T1 * log(2) / 1000, R * log(2)
QB = [(0, 0)] + [(Q_ISO + CV * (t - T1) / 1000, S_ISO + CV * log(t / T1)) for t in range(300, 601, 20)]
Y0, Y1 = 236, 34


def line(pts, color, dash=""):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="2.2"'
               + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")


def dot(x, y, label, dx, dy):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4"/>')
    text(x + dx, y + dy, label)


# --- Left: p-V plane, in units of the initial volume and pressure ---
def left(v, p):
    return 50 + (v - 0.8) / 1.4 * 230, Y0 - p / 1.3 * (Y0 - Y1)


out.append(f'<path d="M50 {Y1}V{Y0}H285" fill="none" stroke="{INK}"/>')
for v in (1, 2):
    x = left(v, 0)[0]
    out.append(f'<path d="M{x:.1f} {Y0}v4" stroke="{INK}"/>')
    text(x, Y0 + 18, str(v))
for p in (0.5, 1):
    y = left(1, p)[1]
    out.append(f'<path d="M50 {y:.1f}h-4" stroke="{INK}"/>')
    text(43, y + 4, f"{p:g}", INK, "end")
line([left(1, 1), left(2, 1)], RED)
line([left(1 + k / 12, 1 / (1 + k / 12)) for k in range(13)] + [left(2, 1)], BLUE, "7 4")
dot(*left(1, 1), "A", -4, -10)
dot(*left(2, 1), "B", 4, -10)
text(left(1.5, 1)[0], left(1, 1)[1] - 8, "a: isobaric", RED)
text(left(1.2, 0)[0] - 4, left(1, 0.52)[1], "b: isotherm,", BLUE)
text(left(1.2, 0)[0] - 4, left(1, 0.52)[1] + 17, "then isochore", BLUE)
text(167, Y0 + 38, "volume / initial volume")
text(0, 0, "pressure / initial pressure", extra=f' transform="translate(13 {(Y0 + Y1) / 2}) rotate(-90)"')


# --- Right: running integral of dQ/T against the heat absorbed so far ---
def right(q, s):
    return 370 + q / 7 * 270, Y0 - s / 16 * (Y0 - Y1)


out.append(f'<path d="M370 {Y1}V{Y0}H645" fill="none" stroke="{INK}"/>')
for q in range(0, 8, 1):
    x = right(q, 0)[0]
    out.append(f'<path d="M{x:.1f} {Y0}v4" stroke="{INK}"/>')
    text(x, Y0 + 18, str(q))
for s in (0, 5, 10, 15):
    y = right(0, s)[1]
    out.append(f'<path d="M370 {y:.1f}h-4" stroke="{INK}"/>')
    text(363, y + 4, str(s), INK, "end")
end = CP * log(2)
out.append(f'<path d="M370 {right(0, end)[1]:.1f}H645" stroke="{INK}" stroke-dasharray="2 4"/>')
line([right(*z) for z in QA], RED)
line([right(*z) for z in QB], BLUE, "7 4")
for q, s in (QA[-1], QB[-1]):
    x, y = right(q, s)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4"/>')
text(376, right(0, end)[1] - 7, f"same total: {end:.1f} J/K", INK, "start")
text(*right(2.75, 10.2), "b", BLUE)
text(*right(5.0, 10.6), "a", RED)
text(507, Y0 + 38, "heat absorbed so far (kJ)")
text(0, 0, "running sum of δQ/T (J/K)", extra=f' transform="translate(332 {(Y0 + Y1) / 2}) rotate(-90)"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

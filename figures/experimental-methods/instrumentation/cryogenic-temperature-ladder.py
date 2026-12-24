"""The ladder of low temperatures and the technique that reaches each rung.

A logarithmic temperature axis from 1 microkelvin to 1000 kelvin. Markers show room temperature
and the normal boiling points of liquid nitrogen and liquid helium-4; bars show the range each
cooling technique covers (pumped helium-4, pumped helium-3, dilution refrigerator, adiabatic
demagnetization of a paramagnetic salt and of nuclear spins). Each technique starts from the
base temperature of the one before it, which is why the bars overlap like steps.
Used by content/experimental-methods/instrumentation/cryogenics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/instrumentation/cryogenic-temperature-ladder.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 690, 330
X0, X1 = 70, 610            # pixel columns of 1e-6 K and 1e3 K
LOG_MIN, LOG_MAX = -6, 3
AXIS_Y = 270

# Fixed points: temperature in K, label, colour.
POINTS = [(293.0, "room, 293 K", INK),
          (77.355, "liquid N\u2082 boils, 77 K", BLUE),
          (4.222, "liquid He-4 boils, 4.2 K", RED)]
# Techniques: lowest and highest temperature in K, label, colour, dash pattern, row.
BARS = [(1.2, 4.222, "pumped He-4", RED, "", 0),
        (0.3, 3.19, "pumped He-3", OCHRE, "8 4", 1),
        (0.002, 0.87, "dilution refrigerator", GREEN, "", 2),
        (0.001, 1.2, "electronic (salt) demagnetization", BLUE, "3 3", 3),
        (1e-6, 0.1, "nuclear demagnetization", INK, "8 3 2 3", 4)]


def x(t):
    """Temperature in kelvin -> pixel column on the logarithmic axis."""
    return round(X0 + (log10(t) - LOG_MIN) / (LOG_MAX - LOG_MIN) * (X1 - X0))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# Axis with a tick per decade.
out.append(f'<path d="M{X0} {AXIS_Y}H{X1}" stroke="{INK}" fill="none"/>')
labels = {-6: "1 \u00b5K", -3: "1 mK", 0: "1 K", 3: "1000 K"}
for k in range(LOG_MIN, LOG_MAX + 1):
    xx = x(10.0 ** k)
    out.append(f'<path d="M{xx} {AXIS_Y}v6" stroke="{INK}"/>')
    text = labels.get(k, f"10<tspan dy=\"-5\" font-size=\"9\">{k}</tspan>")
    out.append(f'<text x="{xx}" y="{AXIS_Y + 20}" text-anchor="middle">{text}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{AXIS_Y + 44}" text-anchor="middle">'
           f'temperature (kelvin, logarithmic scale)</text>')

# Technique bars, one row each, labels to the left of the bar's low end where there is room.
for lo, hi, name, col, dash, row in BARS:
    y = 40 + 34 * row
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x(lo)} {y}H{x(hi)}" stroke="{col}" stroke-width="7"{d}/>')
    out.append(f'<path d="M{x(lo)} {y - 7}v14M{x(hi)} {y - 7}v14" stroke="{col}" stroke-width="2"/>')
    if lo > 1e-5:   # label to the left of the bar, clear of the guides at the fixed points
        out.append(f'<text x="{x(lo) - 8}" y="{y + 4}" text-anchor="end">{name}</text>')
    else:
        out.append(f'<text x="{x(hi) + 8}" y="{y + 4}">{name}</text>')

# Fixed points: vertical dashed guide and a marker on the axis.
for i, (t, name, col) in enumerate(POINTS):
    xx = x(t)
    out.append(f'<path d="M{xx} {AXIS_Y}V{30}" stroke="{col}" stroke-dasharray="2 3"/>')
    out.append(f'<circle cx="{xx}" cy="{AXIS_Y}" r="5" fill="{col}"/>')
    if i == 0:   # room temperature: label to the right, clear of the other guides
        out.append(f'<text x="{xx + 8}" y="{AXIS_Y - 12}" fill="{col}">{name}</text>')
    else:
        out.append(f'<text x="{xx - 6}" y="{AXIS_Y - 12 - 16 * (i - 1)}" text-anchor="end" '
                   f'fill="{col}">{name}</text>')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

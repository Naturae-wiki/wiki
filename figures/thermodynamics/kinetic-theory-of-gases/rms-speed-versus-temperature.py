"""Same temperature, same mean kinetic energy, different speeds.

Left: mean translational kinetic energy (3/2) k T against temperature: one line for every gas.
Right: root-mean-square speed sqrt(3RT/M) of four gases, with the values at 300 K marked.
Used by content/thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/kinetic-theory-of-gases/rms-speed-versus-temperature.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 320
K_B, R = 1.380649e-23, 8.314462618
Y0, Y1 = 262, 34                        # pixel rows of the bottom and the top of both plots
T_MAX, E_MAX, V_MAX = 600.0, 14.0, 2800.0   # kelvins, 1e-21 J, m/s
# name, molar mass in kg/mol, colour, dash pattern
GASES = [("H₂", 2.016e-3, RED, ""), ("He", 4.0026e-3, OCHRE, "9 4"),
         ("N₂", 28.014e-3, BLUE, "4 3"), ("CO₂", 44.009e-3, GREEN, "1.5 3")]


def text(x, y, s, anchor="start", color=INK, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def path(d, color=INK, width=1.0, dash="", extra=""):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dashes}{extra}/>'


def line(points, *style):
    """Polyline through pixel points, with the style arguments of path()."""
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style)


out = []

def energy(T):
    """Mean translational kinetic energy in units of 1e-21 J."""
    return 1.5 * K_B * T * 1e21


def speed(T, M):
    return sqrt(3 * R * T / M)


def axes(x0, width, top, step, title):
    """Frame, ticks and labels; returns the map from (T, value) to pixels."""
    def at(T, v):
        return x0 + T / T_MAX * width, Y0 - v / top * (Y0 - Y1)
    d = f"M{x0} {Y1}V{Y0}H{x0 + width}"
    for T in range(0, 601, 150):
        d += f"M{at(T, 0)[0]:.1f} {Y0}v4"
        out.append(text(at(T, 0)[0], Y0 + 18, T, "middle"))
    for i in range(int(top / step) + 1):
        d += f"M{x0} {at(0, i * step)[1]:.1f}h-4"
        out.append(text(x0 - 7, at(0, i * step)[1] + 4, i * step, "end"))
    out.append(path(d))
    out.append(text(x0 + width / 2, Y0 + 40, "temperature T (K)", "middle"))
    out.append(text(x0 - 8, 20, title))
    return at


# --- Left: energy ---
at = axes(40, 220, E_MAX, 2, "mean kinetic energy (10⁻²¹ J)")
out.append(line([at(0, 0), at(T_MAX, energy(T_MAX))], INK, 2.2))
x, y = at(300, energy(300))
out.append(line([(x, Y0), (x, y), (40, y)], INK, 0.8, "2 3"))
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{INK}"/>')
out.append(text(x + 10, y + 12, "6.2, whatever"))
out.append(text(x + 10, y + 28, "the gas"))

# --- Right: speeds ---
at = axes(356, 250, V_MAX, 400, "rms speed (m/s)")
x = at(300, 0)[0]
out.append(line([(x, Y0), (x, Y1)], INK, 0.8, "2 3"))
for name, M, color, dash in GASES:
    pts = [at(T_MAX * (i / 24) ** 2, speed(T_MAX * (i / 24) ** 2, M)) for i in range(25)]
    out.append(line(pts, color, 2.2, dash))
    out.append(text(pts[-1][0] + 6, pts[-1][1] + 4, name, "start", color))
    xm, ym = at(300, speed(300, M))
    out.append(f'<circle cx="{xm:.1f}" cy="{ym:.1f}" r="4" fill="{color}"/>')
    below = name == "CO₂"
    out.append(text(xm + (6 if below else -6), ym + (17 if below else -8), f"{speed(300, M):.0f}",
                    "start" if below else "end", color))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")

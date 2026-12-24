"""Heat capacities and compressibilities of liquid water at 1 atm, 0 to 99 C.

The table holds values from the IAPWS-95 equation of state (evaluated with
CoolProp 8.1): density, expansion coefficient, isothermal compressibility, c_p. The script then
computes c_V and kappa_S from the two relations derived on the page.
Used by content/thermodynamics/thermodynamic-potentials/response-functions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-potentials/water-response-functions.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", rot=0):
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{turn}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def line(points, color=INK, width=2.0, dash="", fill="none"):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash, fill)


def dot(x, y, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>')


def plot(box, xr, yr, xticks, yticks, xlabel, ylabel, fx="{:g}", fy="{:g}"):
    """Draw the axes of one panel; return the map from data to pixels."""
    x0, y0, x1, y1 = box

    def at(x, y):
        return (x0 + (x - xr[0]) / (xr[1] - xr[0]) * (x1 - x0),
                y1 - (y - yr[0]) / (yr[1] - yr[0]) * (y1 - y0))

    path(f"M{x0} {y0}V{y1}H{x1}")
    for t in xticks:
        path(f"M{at(t, yr[0])[0]:.1f} {y1}v4")
        text(at(t, yr[0])[0], y1 + 17, fx.format(t).replace("-", "−"), anchor="middle")
    for t in yticks:
        path(f"M{x0} {at(xr[0], t)[1]:.1f}h-4")
        text(x0 - 7, at(xr[0], t)[1] + 4, fy.format(t).replace("-", "−"), anchor="end")
    text((x0 + x1) / 2, y1 + 36, xlabel, anchor="middle")
    text(x0 - 40, (y0 + y1) / 2, ylabel, anchor="middle", rot=-90)
    return at


# t (C), rho (kg/m3), beta (1e-6 /K), kappa_T (1e-10 /Pa), c_p (J/(kg K))
WATER = [(0.01, 999.844, -67.58, 5.08811, 4219.41), (4, 999.975, 0.35, 4.94806, 4207.50),
         (10, 999.702, 87.93, 4.78083, 4195.16), (20, 998.207, 206.81, 4.58913, 4184.05),
         (30, 995.649, 303.38, 4.47692, 4179.82), (40, 992.216, 385.48, 4.42376, 4179.41),
         (50, 988.035, 457.78, 4.41729, 4181.34), (60, 983.196, 523.25, 4.44984, 4184.95),
         (70, 977.765, 583.96, 4.51665, 4190.07), (80, 971.790, 641.36, 4.61497, 4196.75),
         (90, 965.310, 696.61, 4.74353, 4205.21), (99, 959.066, 745.25, 4.88498, 4214.53)]
rows = []
for t, rho, beta, kt, cp in WATER:
    cv = cp - (t + 273.15) * (beta * 1e-6) ** 2 / (rho * kt * 1e-10)   # per unit mass, V = 1/rho
    rows.append((t, cp / 1000, cv / 1000, kt, kt * cv / cp))


def panel(box, yr, yticks, ylabel, cols, names, fy):
    """Two curves with the gap between them shaded, meeting at 4 C."""
    at = plot(box, (0, 100), yr, range(0, 101, 20), yticks, "temperature (°C)", ylabel, fy=fy)
    upper, lower = ([at(r[0], r[c]) for r in rows] for c in cols)
    line(upper + lower[::-1], "none", 0, fill="#efe7da")
    line(upper, BLUE, 2.4)
    line(lower, RED, 2.4, "7 4")
    x, y = at(4, rows[1][cols[0]])
    dot(x, y)
    for (tx, ty, s), color in zip(names, (BLUE, RED)):
        text(*at(tx, ty), s, color, "middle")
    return at


SUB = '<tspan font-size="11" font-style="italic" dy="3">%s</tspan>'
at = panel((62, 34, 306, 246), (3.6, 4.3), (3.6, 3.8, 4.0, 4.2), "kJ/(kg K)", (1, 2),
           [(66, 4.215, it("c") + SUB % "p"), (66, 3.88, it("c") + SUB % "V")], "{:.1f}")
text(at(4, 0)[0] + 2, at(0, 4.2075)[1] - 12, "4 °C: equal")
text(184, 20, "specific heats", anchor="middle")
at = panel((404, 34, 648, 246), (4.0, 5.2), (4.0, 4.4, 4.8, 5.2), "10⁻¹⁰ Pa⁻¹", (3, 4),
           [(66, 4.55, it("κ") + SUB % "T"), (66, 4.12, it("κ") + SUB % "S")], "{:.1f}")
text(at(4, 0)[0] + 10, at(0, 4.948)[1], "4 °C: equal")
text(526, 20, "compressibilities", anchor="middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

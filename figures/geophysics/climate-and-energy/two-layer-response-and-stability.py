"""Two lessons from simple climate models.

(a) Warming after an abrupt doubling of CO2 (3.71 W/m^2): two-layer ocean model with feedback
1.2 and exchange 0.7 W m^-2 K^-1, layers of 70 m and 1100 m over 71 % of the Earth, against the
one-temperature model F / lambda (1 - exp(-lambda t / C)).
(b) Upwind scheme for a tracer carried by a constant wind, starting from a square patch and moved
by 5 cells: Courant number 0.5 (10 steps) and 1.25 (4 steps).
Used by content/geophysics/climate-and-energy/climate-models.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geophysics/climate-and-energy/two-layer-response-and-stability.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330
Y0, Y1 = 268, 48
YEAR = 3.15576e7
F, LAM, GAM = 3.71, 1.2, 0.7
C, CD = (1025 * 3990 * depth * 0.71 / YEAR for depth in (70, 1100))  # W yr m^-2 K^-1


def two_layer(years, dt=0.05):
    """Surface warming at every step of an Euler integration (dt in years)."""
    t, d, out = 0.0, 0.0, [0.0]
    for _ in range(round(years / dt)):
        t, d = t + dt * (F - LAM * t - GAM * (t - d)) / C, d + dt * GAM * (t - d) / CD
        out.append(t)
    return out


def upwind(sigma, steps, cells=60):
    q = [1.0 if 8 <= j < 18 else 0.0 for j in range(cells)]
    for _ in range(steps):
        q = [q[j] - sigma * (q[j] - (q[j - 1] if j else 0.0)) for j in range(cells)]
    return q


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def line(pts, color, width=2.2, dash=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def ax(t): return 58 + t / 300 * 262
def ay(v): return Y0 - v / 3.5 * (Y0 - Y1)
def bx(j): return 408 + (j - 5) / 45 * 262
def by(q): return Y0 - (q + 2) / 5 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<path d="M58 {Y1}V{Y0}H320M408 {Y1}V{Y0}H670" fill="none" stroke="{INK}"/>']

out.append(text(8, 20, "(a) Warming after CO₂ doubles", "start"))
for t in (0, 100, 200, 300):
    out.append(f'<path d="M{ax(t):.1f} {Y0}v4" stroke="{INK}"/>' + text(ax(t), Y0 + 19, t))
for v in range(4):
    out.append(f'<path d="M58 {ay(v):.1f}h-4" stroke="{INK}"/>' + text(50, ay(v) + 4, v, "end"))
warm = two_layer(300)
times = [0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25] + list(range(30, 301, 15))
out.append(line([(ax(t), ay(warm[round(t / 0.05)])) for t in times], BLUE))
out.append(line([(ax(t), ay(F / LAM * (1 - exp(-LAM * t / C)))) for t in times], RED, 2.2, "7 4"))
out.append(text(ax(150), ay(3.2), "no deep ocean", "middle", RED))
out.append(text(ax(150), ay(1.95), "with deep ocean", "middle", BLUE))
out.append(text(ax(150), Y0 + 42, "years"))
out.append(text(0, 0, "warming (K)", extra=f' transform="translate(20 {(Y0 + Y1) // 2}) rotate(-90)"'))
print("two-layer warming at 10, 100, 300 yr:", [round(warm[round(t / 0.05)], 2) for t in (10, 100, 300)])

out.append(text(358, 20, "(b) Carrying a tracer 5 cells", "start"))
for j in (10, 20, 30, 40, 50):
    out.append(f'<path d="M{bx(j):.1f} {Y0}v4" stroke="{INK}"/>' + text(bx(j), Y0 + 19, j))
for v in (-2, -1, 0, 1, 2, 3):
    out.append(f'<path d="M408 {by(v):.1f}h-4" stroke="{INK}"/>'
               + text(400, by(v) + 4, str(v).replace("-", "−"), "end"))
exact = [(5, 0), (12.5, 0), (12.5, 1), (22.5, 1), (22.5, 0), (50, 0)]
out.append(line([(bx(j), by(v)) for j, v in exact], INK, 1.2))
good, bad = upwind(0.5, 10), upwind(1.25, 4)
print("range of the unstable run:", round(min(bad), 2), round(max(bad), 2))
out.append(line([(bx(j), by(good[j])) for j in range(5, 51)], BLUE))
out.append(line([(bx(j), by(bad[j])) for j in range(5, 51)], RED, 1.8, "5 3"))
out.append(text(bx(26), by(0.55), "step 0.5 × limit", "start", BLUE))
out.append(text(bx(26), by(2.0), "step 1.25 × limit", "start", RED))
out.append(text(bx(27.5), Y0 + 42, "cell number"))
out.append(text(0, 0, "amount of tracer", extra=f' transform="translate(372 {(Y0 + Y1) // 2}) rotate(-90)"'))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

"""Shapiro delay of a radar echo.

Left: geometry of a signal that passes the Sun at distance b on its way from the Earth to Mars.
Right: extra round-trip time (4GM/c^3) ln[(x_E + r_E)(x_M + r_M)/b^2] for circular coplanar orbits of
the Earth and Mars, against the time from superior conjunction; the line stops where the signal
would touch the Sun (b < solar radius).
Used by content/relativity/solutions/shapiro-delay.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/solutions/radar-echo-delay.py
"""
from math import cos, log, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 310
K = 4 * 1.32712440e20 / 299792458**3 * 1e6   # 4GM/c^3 of the Sun, microseconds
AU, R_SUN = 1.495978707e11, 6.957e8
RE, RM = AU, 1.52368 * AU
TE, TM = 365.256, 686.98                     # orbital periods, days


def delay(days):
    """Impact parameter (m) and extra round-trip time (microseconds)."""
    f = pi + 2 * pi * days * (1 / TE - 1 / TM)     # angle Earth-Sun-Mars
    d = sqrt(RE**2 + RM**2 - 2 * RE * RM * cos(f))
    b = abs(RE * RM * sin(f)) / d
    xe, xm = (d * d + RE**2 - RM**2) / (2 * d), (d * d + RM**2 - RE**2) / (2 * d)
    if xe + RE <= 0 or xm + RM <= 0 or b == 0:
        return b, None
    return b, K * log((xe + RE) * (xm + RM) / b**2)


def rx(t):
    return 435 + (t + 100) / 200 * 220


def ry(v):
    return 245 - v / 300 * 205


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, k):
    return it(s) + f'<tspan font-size="10" dy="3">{k}</tspan>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>'


MID, END = ' text-anchor="middle"', ' text-anchor="end"'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: geometry (not to scale) ---
E, M, SUN, Y = 30, 350, 157, 95
out.append(f'<path d="M{E} {Y}L{SUN} 190L{M} {Y}" stroke="{INK}" fill="none" stroke-dasharray="5 4"/>')
out.append(f'<path d="M{E} {Y}H{M}" stroke="{RED}" stroke-width="2.2"/>')
out.append(f'<path d="M{SUN} 190V{Y}" stroke="{BLUE}" stroke-width="1.8"/>')
out.append(f'<path d="M{SUN} {Y + 9}h9v-9" stroke="{BLUE}" fill="none"/>')
out.append(f'<path d="M102 {Y}l-10 -5v10zM258 {Y}l-10 -5v10z" fill="{RED}"/>')
out.append(f'<circle cx="{SUN}" cy="190" r="26" fill="{INK}"/>')
out.append(f'<circle cx="{E}" cy="{Y}" r="7" fill="{BLUE}"/><circle cx="{M}" cy="{Y}" r="6" fill="{RED}"/>')
out.append(text(E - 8, Y - 18, "Earth") + text(M + 12, Y - 18, "Mars", END) + text(SUN, 234, "Sun", MID))
out.append(text(95, Y - 12, sub("x", "E"), MID) + text(255, Y - 12, sub("x", "P"), MID))
out.append(text(SUN + 8, 142, it("b"), f' fill="{BLUE}"'))
out.append(text(80, 155, sub("r", "E"), END) + text(268, 155, sub("r", "P")))
out.append(text(190, 270, "not to scale", MID))
# --- right: delay ---
out.append(f'<path d="M{rx(-100):.0f} {ry(0):.0f}H{rx(100):.0f}M{rx(-100):.0f} {ry(0):.0f}V{ry(300):.0f}" '
           f'stroke="{INK}" fill="none"/>')
for v in (0, 100, 200, 300):
    out.append(f'<path d="M{rx(-100):.0f} {ry(v):.1f}h-4" stroke="{INK}"/>' + text(rx(-100) - 8, ry(v) + 5, str(v), END))
for t in (-100, -50, 0, 50, 100):
    out.append(f'<path d="M{rx(t):.1f} {ry(0):.0f}v4" stroke="{INK}"/>'
               + text(rx(t), ry(0) + 19, str(t).replace("-", "−"), MID))
t0 = 0.0
while delay(t0 + 0.01)[0] < R_SUN:
    t0 += 0.01
ts = [t0 + 0.02 + (100 - t0 - 0.02) * (i / 30) ** 2.5 for i in range(31)]
for s in (-1, 1):
    p = " ".join(f"{rx(s * t):.1f},{ry(delay(t)[1]):.1f}" for t in ts)
    out.append(f'<polyline points="{p}" fill="none" stroke="{RED}" stroke-width="2.2"/>')
out.append(text(rx(-100) - 8, 22, "extra time of the echo, μs"))
out.append(text(rx(7), ry(262), "Mars behind", "") + text(rx(7), ry(262) + 16, "the Sun", ""))
out.append(text(rx(0), 288, "days from conjunction", MID))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"hidden for +-{t0:.2f} days; maximum {delay(ts[0])[1]:.1f}, at 30 d {delay(30)[1]:.1f}, at 100 d {delay(100)[1]:.1f}")

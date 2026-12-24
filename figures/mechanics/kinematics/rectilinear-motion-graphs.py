"""Position, velocity and acceleration against time for one motion along a line.

The motion is x(t) = t^3 - 6 t^2 + 9 t (x in metres, t in seconds), so v(t) = 3 (t - 1)(t - 3)
and a(t) = 6 t - 12, for 0 <= t <= 4 s. The particle turns round at t = 1 s and t = 3 s, where
v = 0 and x(t) has a flat tangent (dashed vertical lines). On the velocity graph the area where
v > 0 (plain fill) is forward displacement and the area where v < 0 (hatched fill) is backward
displacement; the acceleration is zero at t = 2 s, where |v| is largest during the backward stretch.
Used by content/mechanics/kinematics/rectilinear-motion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/rectilinear-motion-graphs.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # figures/naturae.py
W, H = 600, 460
XL, XR = 80, 560            # pixel columns of t = 0 and t = T_MAX
T_MAX = 4.0
N = 160                     # samples per curve


def x(t):
    return t**3 - 6 * t**2 + 9 * t


def v(t):
    return 3 * t**2 - 12 * t + 9


def a(t):
    return 6 * t - 12


# Panels: (function, label, unit, y range, top pixel row, bottom pixel row, ticks, colour, dash)
PANELS = [
    (x, "x", "m", (0.0, 5.0), 20, 130, (0, 2, 4), BLUE, ""),
    (v, "v", "m/s", (-4.0, 10.0), 165, 295, (-3, 0, 3, 6, 9), GREEN, ""),
    (a, "a", "m/s²", (-13.0, 13.0), 330, 420, (-12, 0, 12), RED, "8 4"),
]


def tx(t):
    return round(XL + t / T_MAX * (XR - XL))


def make_py(lo, hi, top, bot):
    return lambda y: round(bot - (y - lo) / (hi - lo) * (bot - top))


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


ts = [T_MAX * i / N for i in range(N + 1)]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       '<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" '
       f'patternTransform="rotate(45)"><path d="M0 0V6" stroke="{RED}" stroke-width="1.5"/>'
       '</pattern></defs>']

for f, name, unit, (lo, hi), top, bot, ticks, col, dash in PANELS:
    py = make_py(lo, hi, top, bot)
    zero = py(0.0)
    if f is v:
        # Signed areas under v(t): forward (v > 0) plain, backward (v < 0) hatched.
        for (t0, t1, fill, op) in [(0, 1, GREEN, 0.25), (1, 3, "url(#hatch)", 1), (3, 4, GREEN, 0.25)]:
            seg = [t0 + (t1 - t0) * i / 20 for i in range(21)]
            pts = " ".join(f"{tx(t)},{py(v(t))}" for t in seg)
            out.append(f'<polygon points="{tx(t0)},{zero} {pts} {tx(t1)},{zero}" fill="{fill}" '
                       f'fill-opacity="{op}" stroke="none"/>')
    # axes and ticks
    out.append(f'<path d="M{XL} {top}V{bot}M{XL} {zero}H{XR}" fill="none" stroke="{INK}"/>')
    for y in ticks:
        out.append(f'<path d="M{XL} {py(y)}h-4" stroke="{INK}"/>'
                   f'<text x="{XL - 7}" y="{py(y) + 4}" text-anchor="end">{str(y).replace("-", "−")}</text>')
    out.append(f'<text x="{XL - 44}" y="{(top + bot) // 2 + 4}" text-anchor="middle">'
               f'{it(name)}</text><text x="{XL - 44}" y="{(top + bot) // 2 + 19}" '
               f'text-anchor="middle" font-size="10">({unit})</text>')
    # turning points
    for t in (1, 3):
        out.append(f'<path d="M{tx(t)} {top}V{bot}" stroke="{INK}" stroke-width="0.8" '
                   f'stroke-dasharray="3 3"/>')
    # curve
    pts = " ".join(f"{tx(t)},{py(f(t))}" for t in ts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.2"{d}/>')

# markers at the turning points on x(t) and v(t), and at a = 0
px_, pv, pa = (make_py(*p[3], p[4], p[5]) for p in PANELS)
for t in (1, 3):
    out.append(f'<circle cx="{tx(t)}" cy="{px_(x(t))}" r="4" fill="{BLUE}"/>')
    out.append(f'<circle cx="{tx(t)}" cy="{pv(0)}" r="4" fill="{GREEN}"/>')
out.append(f'<rect x="{tx(2) - 4}" y="{pa(0) - 4}" width="8" height="8" fill="{RED}"/>')
out.append(f'<rect x="{tx(2) - 4}" y="{pv(v(2)) - 4}" width="8" height="8" fill="{GREEN}"/>')

# labels
out.append(f'<text x="{tx(1) + 6}" y="{px_(x(1)) - 2}">turning point, {it("v")} = 0</text>')
out.append(f'<text x="{tx(0.4)}" y="{pv(1.2)}" text-anchor="middle" font-size="11">+4 m</text>')
out.append(f'<text x="{tx(2)}" y="{pv(-3.9) - 0}" text-anchor="middle" font-size="11"'
           f' dy="14">−4 m</text>')
out.append(f'<text x="{tx(3.5)}" y="{pv(1.2)}" text-anchor="middle" font-size="11">+4 m</text>')
out.append(f'<text x="{tx(2) + 10}" y="{pa(0) + 18}">{it("a")} = 0: fastest backward motion</text>')

# time axis labels under the last panel
bot = PANELS[-1][5]
for t in range(5):
    out.append(f'<path d="M{tx(t)} {bot}v4" stroke="{INK}"/>'
               f'<text x="{tx(t)}" y="{bot + 17}" text-anchor="middle">{t}</text>')
out.append(f'<text x="{(XL + XR) // 2 - 12}" y="{bot + 35}">{it("t")} (s)</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

"""Bessel functions J_0, J_1, J_2 and the modes of a circular drum.

Left: J_0, J_1, J_2 with the zeros of each marked on the axis. Right: nodal lines of the six
lowest modes J_m(j_{m,s} rho/a) cos(m phi), with their frequencies relative to the first,
j_{m,s} / j_{0,1}. Shaded regions, marked +, move up while the others move down.
Used by content/differential-equations/special-functions/bessel-functions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/special-functions/bessel-functions-and-drum-modes.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
POS = "#a9c3d6"
W, H = 660, 330
TOP, BOT = 30, 280
X_MAX = 14.0


def bessel(m, x, n=200):
    """J_m(x) for integer m, from (1/pi) * integral over [0, pi] of cos(m t - x sin t)."""
    f = [cos(m * pi * i / n - x * sin(pi * i / n)) for i in range(n + 1)]
    return (sum(f) - (f[0] + f[-1]) / 2) / n


def zeros(m, count):
    """First positive zeros of J_m, by scanning for sign changes and bisecting."""
    found, x = [], 0.5
    while len(found) < count:
        a, b = x, x + 0.1
        if bessel(m, a) * bessel(m, b) < 0:
            for _ in range(40):
                c = (a + b) / 2
                a, b = (c, b) if bessel(m, a) * bessel(m, c) > 0 else (a, c)
            found.append(a)
        x += 0.1
    return found


def px(x):
    return 42 + x / X_MAX * 296


def py(y):
    return BOT - (y + 0.5) / 1.5 * (BOT - TOP)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" text-anchor="middle">',
       f'<g fill="none" stroke="{INK}">']
ticks = "".join(f"M{px(x):.1f} {BOT}v4" for x in range(0, 15, 2))
ticks += "".join(f"M{px(0):.1f} {py(y):.1f}h-4" for y in (-0.5, 0, 0.5, 1))
out.append(f'<path d="M{px(0):.1f} {TOP}V{BOT}H{px(X_MAX):.1f}M{px(0):.1f} {py(0):.1f}H{px(X_MAX):.1f}{ticks}"/>')
STYLE = {0: (BLUE, "none"), 1: (RED, "8 4"), 2: (GREEN, "2 3")}
for m, (color, dash) in STYLE.items():
    pts = " ".join(f"{px(i / 5):.1f},{py(bessel(m, i / 5)):.1f}" for i in range(71))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"/>')
    out.append(f'<path d="M206 {44 + 19 * m}h30" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"/>')
out.append("</g>")
for m, (color, _) in STYLE.items():
    for z in (z for z in zeros(m, 4) if z < X_MAX):
        x, y = px(z), py(0)
        if m == 0:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>')
        elif m == 1:
            out.append(f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{color}"/>')
        else:
            out.append(f'<path d="M{x:.1f} {y - 5:.1f}l5 9h-10z" fill="{color}"/>')
MARK = {0: "zeros: dots", 1: "zeros: squares", 2: "zeros: triangles"}
for m in STYLE:
    out.append(f'<text x="242" y="{48 + 19 * m}" text-anchor="start">{it("J")}<tspan font-size="9" dy="3">{m}'
               f'</tspan><tspan dy="-3">, {MARK[m]}</tspan></text>')
for x in range(0, 15, 2):
    out.append(f'<text x="{px(x):.1f}" y="{BOT + 17}">{x}</text>')
for y in (-0.5, 0, 0.5, 1):
    out.append(f'<text x="{px(0) - 8:.1f}" y="{py(y) + 4:.1f}" text-anchor="end">{f"{y:g}".replace("-", "−")}</text>')
out.append(f'<text x="{px(7):.1f}" y="{BOT + 36}">{it("x")}</text>')

# --- Right: six drum modes in order of frequency ---
R = 40
first = zeros(0, 1)[0]
for k, (m, s) in enumerate([(0, 1), (1, 1), (2, 1), (0, 2), (3, 1), (1, 2)]):
    cx, cy = 418 + 97 * (k % 3), 76 + 130 * (k // 3)
    zs = zeros(m, s)
    radii = [R * z / zs[-1] for z in zs]
    out.append(f'<g stroke="{INK}" fill="none"><circle cx="{cx}" cy="{cy}" r="{R}" fill="#fff"/>')
    signs = []
    for i in range(s):
        r0, r1 = (radii[i - 1] if i else 0.0), radii[i]
        if m == 0 and i % 2 == 0:
            hole = f"M{cx - r0:.1f} {cy}a{r0:.1f} {r0:.1f} 0 1 0 {2 * r0:.1f} 0a{r0:.1f} {r0:.1f} 0 1 0 {-2 * r0:.1f} 0Z" if r0 else ""
            out.append(f'<path d="M{cx - r1:.1f} {cy}a{r1:.1f} {r1:.1f} 0 1 0 {2 * r1:.1f} 0a{r1:.1f} {r1:.1f} '
                       f'0 1 0 {-2 * r1:.1f} 0Z{hole}" fill="{POS}" fill-rule="evenodd"/>')
        if m == 0:
            signs.append((0 if i == 0 else (r0 + r1) / 2, 0, (-1) ** i))
        for j in range(2 * m):
            sign = (-1) ** (i + j)
            a, b = (j - 0.5) * pi / m, (j + 0.5) * pi / m
            if sign > 0:
                out.append(f'<path d="M{cx + r0 * cos(a):.1f} {cy - r0 * sin(a):.1f}L{cx + r1 * cos(a):.1f} '
                           f'{cy - r1 * sin(a):.1f}A{r1:.1f} {r1:.1f} 0 0 0 {cx + r1 * cos(b):.1f} {cy - r1 * sin(b):.1f}'
                           f'L{cx + r0 * cos(b):.1f} {cy - r0 * sin(b):.1f}'
                           + (f'A{r0:.1f} {r0:.1f} 0 0 1 {cx + r0 * cos(a):.1f} {cy - r0 * sin(a):.1f}' if r0 else "")
                           + f'Z" fill="{POS}"/>')
            signs.append(((r0 + r1) / 2 if i else r1 * 0.6, j * pi / m, sign))
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" stroke-width="2"/></g>')
    for r, a, sign in signs:
        out.append(f'<text x="{cx + r * cos(a):.1f}" y="{cy - r * sin(a) + 4:.1f}">{"+" if sign > 0 else "−"}</text>')
    out.append(f'<text x="{cx}" y="{cy + R + 17}">({m}, {s})</text>')
    out.append(f'<text x="{cx}" y="{cy + R + 33}">× {zs[-1] / first:.3f}</text>')
out.append('<text x="515" y="22">drum modes (m, s)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

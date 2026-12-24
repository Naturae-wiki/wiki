"""One quiet breath, and the pressure-volume curves of lung, chest wall and both together.

Left: R dV/dt = Pmus(t) - V/C solved for an effort that rises for 1.6 s and then fades;
alveolar pressure = -R * flow, pleural pressure = -5 - V/C_lung - R * flow (cmH2O).
Right: smooth curves with slope 0.2 L/cmH2O at the resting volume, 2.7 L; they are
schematic in shape. Used by
content/physiology/respiratory-physiology/mechanics-of-breathing.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, exp, log, pi
from pathlib import Path

CL, CW, R, TI, TT, DT = 0.2, 0.2, 2.0, 1.6, 4.0, 1e-4
C = 1 / (1 / CL + 1 / CW)


def effort(s):
    return 5.3 * (1 - cos(pi * s / TI)) / 2 if s < TI else 5.3 * exp(-(s - TI) / 0.25)


v, rows, wel, wres = 0.0, [], 0.0, 0.0
for i in range(round(TT / DT)):
    s = i * DT
    q = (effort(s) - v / C) / R
    if i % 1000 == 0:
        rows.append((s, v, q, -R * q, -5 - v / CL - R * q))
    if q > 0 and s < 1.75:
        wel += v / C * q * DT
        wres += R * q * q * DT
    v += q * DT
rows.append((TT, v, 0, 0, -5 - v / CL))
if __name__ == "__main__":
    m = max(rows, key=lambda r: r[1])
    print("C", C, "tau", R * C, "VT", round(m[1], 3), "at", m[0], "Ppl", round(m[4], 2))
    print("flow max/min", max(r[2] for r in rows), min(r[2] for r in rows), "Palv", min(r[3] for r in rows), max(r[3] for r in rows))
    print("work el, res (cmH2O L)", wel, wres, "J", wel * .0980665, wres * .0980665)

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 430
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']
B = ' font-weight="bold"'


def t(x, y, s, a="start", c=INK, w=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{w}>{s}</text>')


def p(d, c=INK, w=1.5, e=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{e}/>')


def poly(pts, c, w=2.5, d=""):
    q = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    o.append(f'<polyline points="{q}" fill="none" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + "/>")


t(10, 18, "One quiet breath (computed)", w=B)
X0, PW = 48, 270
sx = lambda s: X0 + PW * s / TT
o.append(f'<rect x="{X0}" y="30" width="{sx(TI)-X0:.0f}" height="356" fill="#f3eee7"/>')
t(round(sx(TI / 2)), 44, "in", "middle")
t(round(sx(2.4)), 44, "out", "middle")


def panel(y, h, lo, hi, ticks, name, ny):
    f = lambda z: y + h - h * (z - lo) / (hi - lo)
    p(f"M{X0} {y} V{y+h}", INK, 1)
    for k in ticks:
        p(f"M{X0} {f(k):.0f} H{X0+PW}", "#cfc7bd", 1)
        t(X0 - 5, round(f(k)) + 4, str(k).replace("-", "−"), "end")
    t(X0 + PW, ny, name, "end")
    return f


f = panel(54, 80, 0, 0.6, (0, 0.5), "volume above rest, L", 86)
poly([(sx(r[0]), f(r[1])) for r in rows], BLUE)
f = panel(156, 80, -0.8, 0.6, (-0.5, 0, 0.5), "flow, L/s", 236)
poly([(sx(r[0]), f(r[2])) for r in rows], GREEN)
f = panel(258, 128, -9, 2.5, (-8, -5, 0), "pressure, cmH₂O", 266)
poly([(sx(r[0]), f(r[3])) for r in rows], OCHRE)
poly([(sx(r[0]), f(r[4])) for r in rows], RED, 2.5, "7 3")
t(X0 + PW, 304, "alveolar", "end", OCHRE)
t(X0 + PW, 360, "pleural", "end", RED)
for s in range(5):
    t(round(sx(s)), 404, s, "middle")
t(X0 + PW // 2, 422, "time, seconds", "middle")

t(362, 18, "Two springs in balance", w=B)
L0, LW, Y0, LH = 390, 270, 386, 320
lx = lambda q: L0 + LW * (q + 20) / 50
ly = lambda z: Y0 - LH * z / 6
k = CL / (6.6 - 2.7)
a = (6.6 - 2.7) * exp(5 * k)
lung = lambda z: log(a / (6.6 - z)) / k
wall = lambda z: -5 + (z - 2.7) / CW - 2.0 * exp(-(z - 1.4) / 0.25)
p(f"M{L0} {Y0} H{L0+LW}", INK, 1)
p(f"M{lx(0):.0f} {Y0} V60", INK, 1)
p(f"M{L0} {ly(2.7):.0f} H{L0+LW}", "#7d746c", 1, ' stroke-dasharray="2 3"')
for q in (-20, -10, 0, 10, 20, 30):
    p(f"M{lx(q):.0f} {Y0} v4", INK, 1)
    t(round(lx(q)), Y0 + 18, str(q).replace("-", "−"), "middle")
for z in (2, 4, 6):
    t(L0 - 5, round(ly(z)) + 4, z, "end")
    p(f"M{L0} {ly(z):.0f} h4", INK, 1)
t(362, 44, "lung volume, L")
t(L0 + LW // 2, 422, "recoil pressure, cmH₂O", "middle")
zs = [1.6 + 0.2 * i for i in range(20)]
poly([(lx(lung(z)), ly(z)) for z in zs if lung(z) < 28], BLUE)
poly([(lx(wall(z)), ly(z)) for z in zs if -20 < wall(z) < 28], RED, 2.5, "7 3")
poly([(lx(lung(z) + wall(z)), ly(z)) for z in zs if -20 < lung(z) + wall(z) < 28], INK, 3)
for q in (-5, 0, 5):
    o.append(f'<circle cx="{lx(q):.0f}" cy="{ly(2.7):.0f}" r="4" fill="{INK}"/>')
t(656, 258, "resting volume", "end", "#5d554e")
t(480, 180, "chest wall", "end", RED)
t(534, 286, "lung", c=BLUE)
t(604, 186, "both", c=INK, w=B)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

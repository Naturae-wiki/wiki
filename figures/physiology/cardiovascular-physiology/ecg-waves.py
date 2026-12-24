"""One beat of the electrocardiogram, the origin of an upright T wave, and the limb leads as projections.

Trace: sum of smooth bumps placed so that P, PQ, QRS and QT last 102, 156, 100 and 385 ms, the
means of a group of 69 adults of normal weight (Dykiert et al. 2024). Two-cell model: difference
between the action potential of an inner and an outer cell of the wall. Leads: projections of a
vector on axes at 0, 60 and 120 degrees.
Used by content/physiology/cardiovascular-physiology/electrocardiogram-waves.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import atan2, cos, degrees, exp, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 560
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     '<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse">'
     f'<path d="M0 0 L8 4 L0 8 Z" fill="{INK}"/></marker></defs>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']
B = ' font-weight="bold"'


def t(x, y, s, a="start", c=INK, w=""):
    o.append(f'<text x="{round(x)}" y="{round(y)}" text-anchor="{a}" fill="{c}"{w}>{s}</text>')


def p(d, c=INK, w=1.5, e=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{e}/>')


# ---- top: trace on ECG paper, 13 px per small square (0.04 s, 0.1 mV)
S, X0, Y0, NX, NY = 13, 20, 34, 24, 15
p("".join(f"M{X0+i*S} {Y0}v{NY*S}" for i in range(NX + 1) if i % 5) + "".join(f"M{X0} {Y0+i*S}h{NX*S}" for i in range(NY + 1) if i % 5), "#ecd9cf", 0.7)
p("".join(f"M{X0+i*S} {Y0}v{NY*S}" for i in range(0, NX + 1, 5)) + "".join(f"M{X0} {Y0+i*S}h{NX*S}" for i in range(0, NY + 1, 5)), "#cfa595", 1)
base = Y0 + 11 * S
P0, PD, PQ, QRS, QT = 120, 102, 156, 100, 385
q0 = P0 + PQ


def ecg(ms):
    v = 0.13 * exp(-((ms - P0 - PD / 2) / 23) ** 2)
    pts = [(0, 0), (14, -0.08), (24, 0), (47, 0.95), (68, -0.2), (86, -0.03), (100, 0)]
    r = ms - q0
    for (a, ya), (b, yb) in zip(pts, pts[1:]):
        if a <= r < b:
            v += ya + (yb - ya) * (r - a) / (b - a)
    d = r - 293
    return v + 0.28 * exp(-(d / (62 if d < 0 else 42)) ** 2) * (1 if r > 100 else 0)


x = lambda ms: X0 + S * ms / 40
y = lambda mv: base - S * mv * 10
ms = sorted(set(range(0, 961, 12)) | {q0 + k for k in (0, 14, 24, 47, 68, 86, 100)})
o.append('<polyline points="' + " ".join(f"{x(m):.0f},{y(ecg(m)):.0f}" for m in ms) + f'" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>')
t(X0, 20, "One beat, lead II (drawn from mean durations)", w=B)
t(x(P0 + PD / 2), y(0.22), "P", "middle", BLUE, B)
t(x(q0 + 62), y(0.95), "R", "start", RED, B)
t(x(q0 + 8), y(-0.2), "Q", "end", RED, B)
t(x(q0 + 84), y(-0.25), "S", "start", RED, B)
t(x(q0 + 293), y(0.36), "T", "middle", GREEN, B)
for a, b, yy, s, c in ((P0, q0, 248, "PR", BLUE), (q0, q0 + QRS, 248, "QRS", RED), (q0, q0 + QT, 270, "QT", GREEN)):
    p(f"M{x(a):.0f} {yy-4}v8M{x(b):.0f} {yy-4}v8M{x(a):.0f} {yy}H{x(b):.0f}", c, 1.8)
t(x(P0) - 5, 252, "PR 156", "end", BLUE)
t(x(q0 + QRS) + 6, 252, "QRS 100 ms", "start", RED)
t(x(q0 + QT) + 6, 274, "QT 385 ms", "start", GREEN)
R = 352
for i, (h, s, c) in enumerate((("P", "wave spreads through the atria", BLUE), ("P end to Q", "AV node, bundle, branches: silent", INK),
                               ("QRS", "wave spreads through the ventricles", RED), ("ST", "all ventricular cells excited: flat", INK),
                               ("T", "ventricles recover", GREEN))):
    t(R, 52 + 36 * i, h, c=c, w=B)
    t(R, 67 + 36 * i, s)
t(R, 246, "Small square: 0.04 s wide, 0.1 mV high")
t(R, 262, "Large square: 0.2 s wide, 0.5 mV high")

# ---- bottom left: two cells
t(X0, 306, "Why T points the same way as R", w=B)
sg = lambda z: 1 / (1 + exp(-z))
ap = lambda m, on, off: -88 + 108 * sg((m - on) / 3) * sg((off - m) / 14)
inner = lambda m: ap(m, 40, 340)
outer = lambda m: ap(m, 75, 305)
ax = lambda m: 62 + 0.56 * m
ay = lambda v: 355 - 0.72 * v
M = sorted(set(range(0, 441, 10)) | {30 + 3 * i for i in range(20)})
for f, c, d in ((inner, BLUE, ""), (outer, OCHRE, ' stroke-dasharray="6 3"')):
    p("M" + "L".join(f"{ax(m):.0f} {ay(f(m)):.0f}" for m in M), c, 2.2, d)
t(46, ay(20) + 4, "+20", "end")
t(46, ay(-88) + 4, "−88", "end")
t(46, 326, "mV", "end")
t(ax(100), ay(-10) + 7, "inner cell", c=BLUE)
t(ax(100), ay(-10) + 24, "outer cell, dashed:", c=OCHRE)
t(ax(100), ay(-10) + 39, "later, shorter", c=OCHRE)
by = 515
p(f"M{ax(0):.0f} {by}H{ax(440):.0f}", "#9a918a", 1, ' stroke-dasharray="2 3"')
p("M" + "L".join(f"{ax(m):.0f} {by-0.55*(inner(m)-outer(m)):.0f}" for m in M), INK, 2.2)
t(ax(75), 462, "R", "start", RED, B)
Tm = max(range(150, 440), key=lambda m: inner(m) - outer(m))
t(ax(Tm), by - 0.55 * (inner(Tm) - outer(Tm)) - 6, "T", "middle", GREEN, B)
t(ax(0), 536, "difference, inner minus outer")
p(f"M{ax(340):.0f} 532h56", INK, 2)
t(ax(340) + 62, 536, "0.1 s")
print("T model max", round(inner(Tm) - outer(Tm)), "at", Tm)

# ---- bottom right: Einthoven triangle
t(R, 306, "Limb leads: one vector, three shadows", w=B)
I, III = 0.6, 0.3
vx, vy = I, (I + 2 * III) / sqrt(3)
ang, mag = degrees(atan2(vy, vx)), sqrt(vx * vx + vy * vy)
print("angle", ang, "mag", mag, "II", mag * cos(radians(60 - ang)))
L, cx, cy = 200, 510, 400
h = L * sqrt(3) / 2
V = {"RA": (cx - L / 2, cy - h / 3), "LA": (cx + L / 2, cy - h / 3), "LL": (cx, cy + 2 * h / 3)}
k = 62
for a, b, th, val, c, nx, ny in (("RA", "LA", 0, I, BLUE, 0, -1), ("RA", "LL", 60, mag * cos(radians(60 - ang)), RED, -.866, .5), ("LA", "LL", 120, III, GREEN, .866, .5)):
    (x1, y1), (x2, y2) = V[a], V[b]
    p(f"M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}", "#9a918a", 1.2)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    ex, ey = mx + k * val * cos(radians(th)), my + k * val * sin(radians(th))
    p(f"M{mx:.0f} {my:.0f}L{ex:.0f} {ey:.0f}", c, 5)
    p(f"M{cx} {cy}L{mx:.0f} {my:.0f}M{cx+k*vx:.0f} {cy+k*vy:.0f}L{ex:.0f} {ey:.0f}", c, 0.9, ' stroke-dasharray="3 3"')
p(f"M{cx} {cy}L{cx+k*vx:.0f} {cy+k*vy:.0f}", INK, 2.6, ' marker-end="url(#a)"')
t(V["RA"][0] - 6, V["RA"][1] + 4, "right arm", "end")
t(V["LA"][0] + 5, V["LA"][1] + 4, "left arm")
t(cx, V["LL"][1] + 17, "left leg", "middle")
t(cx, V["RA"][1] - 9, "lead I: +0.6 mV", "middle", BLUE)
t(438, 442, "lead II:", "end", RED)
t(438, 457, "+0.9 mV", "end", RED)
t(586, 442, "lead III:", "start", GREEN)
t(586, 457, "+0.3 mV", "start", GREEN)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

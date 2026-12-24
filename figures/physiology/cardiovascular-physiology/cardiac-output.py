"""What preload, afterload and contractility do to the pressure-volume loop, and the ventricular function curve.

Model: end-systolic pressure P = E (ESV - V0), arterial pressure at end of ejection P = Ea SV,
so SV = E (EDV - V0) / (E + Ea); relaxed ventricle P = A (exp(K V) - 1).
Used by content/physiology/cardiovascular-physiology/cardiac-output.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import exp, log
from pathlib import Path

E, EA, V0, ED = 2.8, 1.3, 7, 138
A, K = 0.6628, 0.018
sv = lambda ed=ED, e=E, ea=EA: e * (ed - V0) / (e + ea)
fill = lambda v: A * (exp(K * v) - 1)
edv = lambda p: log(p / A + 1) / K

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 500
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']


def t(x, y, s, a="start", c=INK, w=""):
    o.append(f'<text x="{round(x)}" y="{round(y)}" text-anchor="{a}" fill="{c}"{w}>{s}</text>')


def p(d, c=INK, w=1.5, e="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}"{e}/>')


B = ' font-weight="bold"'
PW, X = 180, [44, 266, 488]
sy = lambda q: 212 - 165 * q / 150


def loop(x0, ed, e, ea, c, w, dash="", f="none"):
    sx = lambda v: x0 + PW * v / 175
    s = sv(ed, e, ea)
    es, pe = ed - s, ea * s
    pts = [(es + s * i / 8, fill(es + s * i / 8)) for i in range(9)]        # filling
    pts += [(ed, 0.70 * pe)]                                                # valve opens
    pts += [(ed - s * u, pe * (0.70 + 0.42 * u * 2 - 0.54 * u * u)) for u in (0.2, 0.4, 0.6, 0.8, 1)]
    p("M" + "L".join(f"{sx(a):.0f} {sy(b):.0f}" for a, b in pts) + "Z", c, w, dash, f)
    return s


cases = [("More preload", dict(ed=158), BLUE), ("More afterload", dict(ea=EA * 1.3), RED),
         ("Stronger contraction", dict(e=E * 1.5), GREEN)]
for x0, (name, k, c) in zip(X, cases):
    sx = lambda v: x0 + PW * v / 175
    t(x0 + PW / 2, 18, name, "middle", c, B)
    p(f"M{x0} 40 V212 H{x0+PW}", INK, 1)
    for q in (0, 50, 100, 150):
        if x0 == X[0]:
            t(x0 - 5, sy(q) + 4, q, "end")
    for v in (0, 50, 100, 150):
        t(sx(v), 227, v, "middle")
    for e, d in {E: ' stroke-dasharray="2 3"', k.get("e", E): ' stroke-dasharray="2 3"'}.items():
        vt = min(V0 + 148 / e, 175)
        p(f"M{sx(V0):.0f} {sy(0):.0f}L{sx(vt):.0f} {sy(e*(vt-V0)):.0f}", INK if e == E else c, 1.2, d)
    s0 = loop(x0, ED, E, EA, INK, 1.5, ' stroke-dasharray="6 3"')
    a = dict(ed=ED, e=E, ea=EA)
    a.update(k)
    s1 = loop(x0, c=c, w=2.6, **a)
    t(x0 + PW / 2, 262, f"stroke volume {s0:.0f} → {s1:.0f} mL", "middle", c)
    print(name, round(s0, 1), round(s1, 1))
t(X[0] + 4, 34, "mmHg")
t(X[1] + PW / 2, 243, "volume, mL", "middle")

# ventricular function curves
FX, FY, FW, FH = 60, 455, 330, 160
fx = lambda q: FX + FW * q / 25
fy = lambda s: FY - FH * s / 150
t(FX, 288, "Ventricular function curves", w=B)
p(f"M{FX} {FY-FH} V{FY} H{FX+FW}", INK, 1)
for q in (0, 5, 10, 15, 20, 25):
    p(f"M{fx(q):.0f} {FY}v4", INK, 1)
    t(fx(q), FY + 17, q, "middle")
for s in (0, 50, 100, 150):
    t(FX - 5, fy(s) + 4, s, "end")
t(FX + 5, 306, "stroke volume, mL")
t(FX + FW / 2, FY + 34, "filling pressure at end of diastole, mmHg", "middle")
for e, c, w, d in ((E * 1.5, GREEN, 2.2, ' stroke-dasharray="8 3"'), (E, INK, 2.6, ""), (0.9, OCHRE, 2.2, ' stroke-dasharray="3 3"')):
    q = [0.4 + 0.2 * i for i in range(8)] + [2 + i for i in range(24)]
    p("M" + "L".join(f"{fx(z):.0f} {fy(max(0, sv(edv(z), e))):.0f}" for z in q if edv(z) > V0), c, w, d)
t(fx(25) + 6, fy(sv(edv(25), E * 1.5)) + 4, "stronger", c=GREEN)
t(fx(25) + 6, fy(sv(edv(25))) + 10, "normal")
t(fx(25) + 6, fy(sv(edv(25), 0.9)) + 4, "weak", c=OCHRE)
pr = fill(ED)
o.append(f'<circle cx="{fx(pr):.0f}" cy="{fy(sv()):.0f}" r="5" fill="{INK}"/>')
t(fx(pr) + 9, fy(sv()) + 17, "rest")
print("rest filling", pr, [round(sv(edv(z))) for z in (4, 8, 16)], [round(sv(edv(z),.9)) for z in (4, 8, 16)])
for i, s in enumerate(("Dashed loop: the resting beat.", "Thick loop: one thing changed.",
                       "Dotted line: strongest", "contraction; every loop", "ends on it.")):
    t(478, 330 + 18 * i, s)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

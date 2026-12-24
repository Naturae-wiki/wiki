"""Pressures and volume of the left heart in one beat, and the pressure-volume loop.

Everything plotted comes from a small model: left atrium and ventricle as chambers whose
stiffness varies in time, valves that open only forwards, and an artery that stores blood
and leaks it to the body. Parameters were adjusted so that the volumes, the artery's
pressures and the times of the phases agree with typical measured values.
Used by content/physiology/cardiovascular-physiology/cardiac-cycle.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, exp, pi
from pathlib import Path

T, DT = 0.8, 2e-4
EMAX, V0, A, K = 2.8435, 7.3271, 0.6628, 0.018          # ventricle: mmHg/mL, mL, mmHg, 1/mL
KA, KB, V0A = 0.2023, 0.2924, 3.1472                    # atrium: relaxed, added by contraction, mL
PV, RV, RM, RA, RS, C = 13.4287, 0.0181 * 3, 0.0066, 0.0095, 0.8954, 1.4945


def bump(t, start, rise, fall):
    t = (t - start) % T
    if t < rise:
        return 0.5 * (1 - cos(pi * t / rise))
    return 0.5 * (1 + cos(pi * (t - rise) / fall)) if t < rise + fall else 0.0


def beat(n=25):
    v, a, p, out, N = 130.0, 50.0, 85.0, [], round(T / DT)
    for b in range(n):
        for i in range(N):
            t = i * DT
            e = bump(t, 0, 0.3251, 0.095) ** 0.4977
            pv = e * EMAX * (v - V0) + (1 - e) * A * (exp(K * v) - 1)
            pa = (KA + KB * bump(t, -0.13, 0.09, 0.09)) * (a - V0A)
            qm, qa = max(0, (pa - pv) / RM), max(0, (pv - p) / RA)
            if b == n - 1:
                out.append((t, pv, p, pa, v, qm, qa))
            v += DT * (qm - qa)
            a += DT * ((PV - pa) / RV - qm)
            p += DT * (qa - p / RS) / C
    return out


o_ = beat()
ed, es = max(r[4] for r in o_), min(r[4] for r in o_)
ej = [r[0] for r in o_ if r[6] > 1]
mc = max((r[0] for r in o_ if r[5] > 1 and r[0] < 0.15), default=0.0)
mo = min(r[0] for r in o_ if r[5] > 1 and r[0] > 0.2)
work = sum(-(x[1] + y[1]) / 2 * (y[4] - x[4]) for x, y in zip(o_, o_[1:] + o_[:1]))
at = lambda s: min(o_, key=lambda r: abs(r[0] - s % T))
if __name__ == "__main__":
    print(f"EDV {ed:.1f} ESV {es:.1f} SV {ed-es:.1f} EF {(ed-es)/ed:.3f}")
    print(f"mitral shuts {mc:.3f}, ejection {ej[0]:.3f}-{ej[-1]:.3f}, mitral opens {mo:.3f}")
    print("max LV, Ao max/min, LA max/min", *(round(z, 1) for z in (max(r[1] for r in o_), max(r[2] for r in o_), min(r[2] for r in o_), max(r[3] for r in o_), min(r[3] for r in o_))))
    print(f"work {work:.0f} mmHg mL = {work*1.33322e-4:.2f} J; EDP {at(mc)[1]:.1f}; P end ejection {at(ej[-1])[1]:.0f}, open {at(ej[0])[1]:.0f}, LV min {min(r[1] for r in o_):.1f}")
    print("volume before atrial kick", round(at(-0.13)[4], 1))

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 470
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     '<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
     f'<path d="M0 0 L8 4 L0 8 Z" fill="{INK}"/></marker></defs>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']


def t(x, y, s, a="start", c=INK, w=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{w}>{s}</text>')


def p(d, c=INK, w=1.5, e=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{e}/>')


B = ' font-weight="bold"'
S0 = -0.16                       # the drawn beat starts just before the atria contract
X0, PW = 44, 372
sx = lambda s: X0 + PW * (s - S0) / T
sp = lambda q: 262 - 206 * q / 130
sv = lambda q: 392 - 100 * (q - 30) / 120
# phase bands
edges = [S0, mc, ej[0], ej[-1], mo, T + S0]
for i, (a, b) in enumerate(zip(edges, edges[1:])):
    x1, x2 = round(sx(a)), round(sx(b))
    if i % 2:
        o.append(f'<rect x="{x1}" y="38" width="{x2-x1}" height="396" fill="#ece6dd"/>')
    t((x1 + x2) // 2, 34, i + 1, "middle", w=B)
t(X0, 16, "Left heart in one beat (computed)", w=B)
for q in (0, 40, 80, 120):
    t(X0 - 5, round(sp(q)) + 4, q, "end")
t(X0 + 4, 52, "mmHg")
for q in (50, 100, 140):
    t(X0 - 5, round(sv(q)) + 4, q, "end")
t(X0 + 4, 288, "mL")
p(f"M{X0} 40 V262 H{X0+PW} M{X0} 276 V392 H{X0+PW}", INK, 1)
seq = [S0 + 0.01 * i for i in range(81)]
seq = sorted(seq + [mc, ej[0], ej[-1], mo])


def line(col, f, c, w, d=""):
    q = " ".join(f"{sx(s):.0f},{f(at(s)[col]):.0f}" for s in seq)
    o.append(f'<polyline points="{q}" fill="none" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + "/>")


line(2, sp, RED, 2, "7 3")
line(3, sp, GREEN, 2, "2 3")
line(1, sp, INK, 2.5)
line(4, sv, BLUE, 2.5)
t(412, 88, "aorta", "end", RED)
t(152, 180, "ventricle")
p("M150 176 L131 170", "#7d746c", 1)
t(412, 238, "atrium", "end", GREEN)
t(154, 300, "ventricular volume", c=BLUE)
# valves
t(X0 - 5, 410, "M", "end", GREEN, B)
t(X0 - 5, 428, "A", "end", RED, B)
for y, a, b, c in ((406, S0, mc, GREEN), (406, mo, T + S0, GREEN), (424, ej[0], ej[-1], RED)):
    p(f"M{round(sx(a))} {y} H{round(sx(b))}", c, 7)
t(X0, 450, "M, A: bar where the mitral or aortic valve is open")
for s in (0, 0.2, 0.4, 0.6):
    p(f"M{round(sx(s))} 262 v4", INK, 1)
t(X0, 466, "Axis marks every 0.2 s; whole width 0.8 s")

# loop
L0, LW = 478, 186
lx = lambda v: L0 + LW * v / 160
ly = lambda q: 330 - 250 * q / 130
t(440, 16, "Pressure–volume loop", w=B)
t(L0 - 6, 72, "mmHg", "start")
p(f"M{L0} 80 V330 H{L0+LW}", INK, 1)
for q in (0, 40, 80, 120):
    t(L0 - 5, round(ly(q)) + 4, q, "end")
for v in (0, 50, 100, 150):
    t(round(lx(v)), 346, v, "middle")
t(L0 + LW // 2, 364, "volume, mL", "middle")
pts = " ".join(f"{lx(at(s)[4]):.0f},{ly(at(s)[1]):.0f}" for s in seq)
o.append(f'<polygon points="{pts}" fill="#e6edf1" stroke="{BLUE}" stroke-width="2.5"/>')
vt = V0 + 125 / EMAX
p(f"M{lx(V0):.0f} {ly(0):.0f} L{lx(vt):.0f} {ly(125):.0f}", OCHRE, 1.5, ' stroke-dasharray="6 3"')
t(486, 60, "strongest contraction", c=OCHRE)
mid = round((lx(ed) + lx(es)) / 2)
t(mid, 200, "area =", "middle")
t(mid, 215, "work", "middle")
t(mid + 6, 306, "5, 1 fill", "middle")
t(round(lx(ed)) + 6, 200, "2")
t(mid, 88, "3 eject", "middle")
t(round(lx(es)) - 6, 200, "4", "end")
t(440, 396, "1 atria contract")
t(440, 412, "2 contraction, valves shut")
t(440, 428, "3 ejection")
t(440, 444, "4 relaxation, valves shut")
t(440, 460, "5 passive filling")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

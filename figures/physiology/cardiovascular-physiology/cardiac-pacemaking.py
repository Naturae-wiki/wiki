"""Route of excitation through the heart, and computed pacemaker potentials.

Left: schematic section with the conduction path and rounded arrival times.
Right: three voltage traces built from cycle time = AP time + (threshold - lowest V) / slope.
Used by content/physiology/cardiovascular-physiology/cardiac-conduction-and-pacemaking.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 440
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     '<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
     f'<path d="M0 0 L8 4 L0 8 Z" fill="{GREEN}"/></marker></defs>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']


def t(x, y, s, a="start", c=INK, w=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{w}>{s}</text>')


def p(d, c=INK, w=1.5, fill="none", e=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{e}/>')


B = ' font-weight="bold"'
t(10, 18, "Route of one beat (seen from the front)", w=B)
# myocardium with four cavities
p("M86 86 Q52 110 56 172 Q46 260 112 326 Q160 374 200 388 Q262 350 288 268 Q300 214 280 172 Q286 112 246 92 Q200 74 168 92 Q124 70 86 86 Z", "#a48b80", 1.5, "#ead3cc")
p("M94 100 Q68 122 72 160 H154 V106 Q122 88 94 100 Z", "#a48b80", 1, "#fff")
p("M178 106 V160 H264 Q268 122 238 106 Q204 92 178 106 Z", "#a48b80", 1, "#fff")
p("M72 186 Q70 262 128 318 Q152 340 168 344 Q150 262 148 186 Z", "#a48b80", 1, "#fff")
p("M184 186 Q184 270 204 326 Q232 290 242 240 Q248 206 242 186 Z", "#a48b80", 1, "#fff")
# fibrous plane
p("M56 173 H154 M174 173 H280", OCHRE, 6)
for x, y, s in ((112, 134, "RA"), (222, 134, "LA"), (112, 226, "RV"), (212, 226, "LV")):
    t(x, y, s, "middle", "#7d746c", B)
# atrial spread
for d in ("M92 98 Q120 84 150 96 Q200 78 238 98", "M86 104 Q64 124 64 150", "M92 104 Q134 116 158 144"):
    p(d, GREEN, 2, e=' stroke-dasharray="5 3" marker-end="url(#a)"')
o.append(f'<ellipse cx="86" cy="96" rx="7" ry="10" fill="{RED}"/>')
o.append(f'<ellipse cx="162" cy="156" rx="7" ry="8" fill="{BLUE}"/>')
# His, branches, Purkinje
p("M162 164 V200", BLUE, 4)
p("M162 200 Q158 280 176 346 Q150 352 120 326 Q84 290 66 240", BLUE, 2)
p("M162 200 Q172 292 201 340 Q228 316 244 272 Q256 238 252 208", BLUE, 2)
# labels
L = [(312, 60, 92, 88, "1  sinoatrial node", "0 ms", RED), (312, 152, 172, 155, "2  AV node", "about 60 ms", BLUE),
     (312, 204, 166, 186, "3  AV bundle", "about 140 ms", BLUE), (312, 268, 252, 238, "4  Purkinje network", "about 180 ms", BLUE)]
for x, y, x2, y2, s, m, c in L:
    p(f"M{x2} {y2} L{x-4} {y-4}", "#7d746c", 1)
    t(x, y, s, c=c)
    t(x + 16, y + 15, m)
t(10, 410, "Thick ochre line: fibrous plate, does not conduct.", c=OCHRE)
t(10, 428, "Dashed arrows: spread through atrial muscle.", c=GREEN)

# right: traces
X0, PW = 494, 176
AP = 0.30


def trace(low, slope, T=2.0, thr=-40.0):
    pts, s0 = [], 0.0
    td = (thr - low) / slope
    while s0 < T:
        pts.append((s0, low))
        pts.append((s0 + td, thr))
        for k in range(1, 4):
            pts.append((s0 + td + 0.04 * k / 3, thr + 50 * (1 - cos(pi * k / 3)) / 2))
        for k in range(1, 8):
            pts.append((s0 + td + 0.04 + 0.26 * k / 7, 10 + (low - 10) * (1 - cos(pi * k / 7)) / 2))
        s0 += td + AP
    out = []
    for i, (x, v) in enumerate(pts):
        if x > T:
            (xa, va) = pts[i - 1]
            out.append((T, va + (v - va) * (T - xa) / (x - xa)))
            break
        out.append((x, v))
    return out, 60 / (td + AP)


t(440, 18, "Pacemaker voltage (computed)", w=B)
rows = [("more sympathetic", -60, 80, RED, 46), ("at rest", -60, 40, INK, 172), ("more vagal", -65, 25, BLUE, 298)]
for name, low, slope, c, y in rows:
    sy = lambda v: y + 92 - (v + 70) * 80 / 85
    pts, rate = trace(low, slope)
    t(440, y - 6, f"{name}: {rate:.0f} per minute", c=c)
    for v in (0, -40, -65):
        t(X0 - 6, round(sy(v)) + 4, str(v).replace("-", "−"), "end")
    p(f"M{X0} {round(sy(-40))} H{X0+PW}", "#b8aea2", 1, e=' stroke-dasharray="3 3"')
    p(f"M{X0} {y+6} V{y+94} H{X0+PW}", INK, 1)
    q = " ".join(f"{X0+PW*a/2:.0f},{sy(b):.0f}" for a, b in pts)
    o.append(f'<polyline points="{q}" fill="none" stroke="{c}" stroke-width="2"/>')
    print(name, round(rate, 1))
t(440, 86, "mV")
for s in (0, 1, 2):
    t(round(X0 + PW * s / 2) - (4 if s == 2 else 0), 408, s, "middle")
t(X0 + PW // 2 - 6, 428, "time, s (dashed: threshold)", "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

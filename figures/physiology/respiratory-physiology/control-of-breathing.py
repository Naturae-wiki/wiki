"""The breathing control loop, and where its two halves settle.

Figure for physiology/respiratory-physiology/control-of-breathing.
Right panel: lung line P = PI + 863 * VCO2 / VA (rest, inhaled 2% CO2, doubled CO2
production) and a linear controller VA = V0 + S * (P - 40) with S = 3.0 L/min per 1% CO2
(rounded from Goldberg et al. 2017). The script prints the numbers used in the page.
Run: python3 control-of-breathing.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
S = 3.0 / 7.13
PIN = 0.02 * 713
V0 = 863 * 0.2 / 40


def lung(p, vco2=0.2, pin=0.0):
    return 863 * vco2 / (p - pin)


def ctrl(p):
    return V0 + S * (p - 40)


def cross(vco2, pin):
    lo, hi = 35, 80
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lung(mid, vco2, pin) > ctrl(mid) else (lo, mid)
    return lo


p2, p3 = cross(0.2, PIN), cross(0.4, 0)
print(f"S {S:.3f}  V0 {V0:.2f}  gain {S * 40 / V0:.2f}  PI {PIN:.1f}")
print(f"inhaled: P {p2:.1f} V {ctrl(p2):.2f}   production doubled: P {p3:.1f} V {ctrl(p3):.2f}")
print(f"linear estimate {PIN / (1 + S * 40 / V0):.1f}")

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
       f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def box(x, y, w, h, col, *lines):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}" '
               f'fill-opacity="0.18" stroke="{col}" stroke-width="1.5"/>')
    y0 = y + h // 2 + 4 - 7 * (len(lines) - 1)
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 14 * i, s)


def arrow(d):
    out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.5" marker-end="url(#a)"/>')


B = ' font-weight="bold"'
text(8, 18, "The loop", "start", B)
box(8, 30, 118, 36, INK, "cortex, emotion")
box(206, 30, 118, 36, INK, "pons")
out.append(f'<rect x="8" y="92" width="316" height="124" rx="8" fill="none" stroke="{INK}" '
           'stroke-dasharray="5 3"/>')
text(16, 109, "medulla", "start", ' font-style="italic"')
box(116, 100, 118, 40, RED, "preBötzinger", "rhythm")
box(190, 164, 126, 42, OCHRE, "central sensors", "CO₂, H⁺")
box(16, 164, 126, 42, BLUE, "nucleus of the", "solitary tract")
arrow("M250 66L214 98")
arrow("M94 164L140 142")
arrow("M240 164L206 142")
box(24, 250, 110, 40, GREEN, "motor neurons,", "muscles")
arrow("M116 124H4V270H22")
arrow("M67 66V92")
text(74, 82, "voluntary", "start", ' font-size="11"')
box(24, 338, 110, 40, GREEN, "ventilation", "of the lungs")
arrow("M79 290V336")
box(190, 338, 134, 40, INK, "arterial blood", "CO₂, H⁺, O₂")
arrow("M134 358H188")
box(152, 256, 96, 40, BLUE, "carotid body", "O₂, CO₂, H⁺")
arrow("M214 338V298")
arrow("M184 256L134 208")
arrow("M290 338V208")
arrow("M134 346H143V236L112 208")
text(148, 326, "stretch", "start", ' font-size="11"')

X0, X1, Y0, Y1 = 390, 664, 34, 334
PA, PB, VB = 30, 60, 12


def X(p):
    return round(X0 + (X1 - X0) * (p - PA) / (PB - PA))


def Y(v):
    return round(Y1 - (Y1 - Y0) * v / VB)


text(X0 - 30, 18, "Where the loop settles", "start", B)
out.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="none" stroke="{INK}"/>')
for p in range(30, 61, 10):
    out.append(f'<path d="M{X(p)} {Y1}v5" stroke="{INK}"/>')
    text(X(p), Y1 + 19, p)
for v in range(0, 13, 4):
    out.append(f'<path d="M{X0 - 5} {Y(v)}H{X0}" stroke="{INK}"/>')
    text(X0 - 9, Y(v) + 4, v, "end")
text((X0 + X1) // 2, Y1 + 38, "arterial CO₂ pressure / mmHg")
out.append('<text x="358" y="184" text-anchor="middle" transform="rotate(-90 358 184)">'
           'alveolar ventilation / L/min</text>')
for vco2, pin, col, dash in ((0.2, 0, BLUE, ""), (0.2, PIN, GREEN, "3 3"), (0.4, 0, OCHRE, "9 4")):
    pts = " ".join(f"{X(p)},{Y(lung(p, vco2, pin))}" for p in range(30, 61, 2)
                   if lung(p, vco2, pin) <= VB)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.2"{d}/>')
out.append(f'<path d="M{X(30)} {Y(ctrl(30))}L{X(56)} {Y(ctrl(56))}" stroke="{RED}" stroke-width="3"/>')
for p, n, dx, dy in ((40, "1", -4, 22), (p2, "2", 12, 14), (p3, "3", 0, -12), (40, "4", 12, -6)):
    v = lung(40, 0.4) if n == "4" else ctrl(p)
    fill = "#fff" if n == "4" else INK
    out.append(f'<circle cx="{X(p)}" cy="{Y(v)}" r="4.5" fill="{fill}" stroke="{INK}"/>')
    text(X(p) + dx, Y(v) + dy, n, extra=B)
text(X(54.3), Y(11.2), "controller", "end", f' fill="{RED}"')
text(X(59.5), Y(5.3), "production x 2", "end", f' fill="{OCHRE}"')
text(X(59.5), Y(2.1), "rest", "end", f' fill="{BLUE}"')
text(X(37.8), Y(11.0), "2% CO₂", "start", f' fill="{GREEN}"')
text(X(37.8), Y(10.4), "inhaled", "start", f' fill="{GREEN}"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

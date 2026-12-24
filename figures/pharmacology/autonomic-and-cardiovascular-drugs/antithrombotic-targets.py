"""Targets of antiplatelet, anticoagulant and fibrinolytic drugs, and the slow onset
of a drug that lowers synthesis of clotting factors.

Used by content/pharmacology/autonomic-and-cardiovascular-drugs/antithrombotic-drugs.md
Right: level L(t) = 0.2 + 0.8 * 2**(-t/T) after synthesis falls to 20 % at t = 0, for
half-lives T = 6 h and 60 h (rounded, illustrative values).
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 430
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="white"/>', '<defs>']
for n, c in (("k", INK), ("r", RED), ("b", BLUE), ("g", GREEN)):
    o.append(f'<marker id="{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
             f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>')
o.append('</defs>')
HEAD = {INK: "k", RED: "r", BLUE: "b", GREEN: "g"}


def text(x, y, s, anchor="start", c=INK, bold=False, size=12):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    b = ' font-weight="bold"' if bold else ""
    z = "" if size == 12 else f' font-size="{size}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{b}{z}>{s}</text>')


def path(d, c=INK, w=1.5, fill="none", dash=""):
    q = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{q}/>')


def arrow(d, c=INK, w=1.5, dash=""):
    q = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{q} marker-end="url(#{HEAD[c]})"/>')


def box(x, y, w, h, c=INK, fill="none", dash=""):
    q = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.5"{q}/>')


def curve(pts, c, w=2.2, dash=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", dash)


text(12, 22, "Targets (box) and drugs that act there", bold=True, size=13)
text(100, 48, "PLATELETS", "middle", RED, True, 11)
text(300, 48, "COAGULATION", "middle", BLUE, True, 11)
def step(x, y, name, drug, c):
    box(x, y, 172, 42, c)
    text(x + 86, y + 17, name, "middle", bold=True, size=11)
    text(x + 86, y + 33, drug, "middle", c, size=11)
step(14, 58, "COX-1, makes TXA2", "− aspirin", RED)
step(14, 124, "ADP receptor P2Y12", "− clopidogrel", RED)
step(14, 190, "GPIIb/IIIa", "− tirofiban", RED)
step(214, 58, "factors II, VII, IX, X made", "− warfarin", BLUE)
step(214, 124, "factor Xa", "− apixaban, heparins", BLUE)
step(214, 190, "thrombin (IIa)", "− dabigatran, heparin", BLUE)
arrow("M14 79H5V211H13", RED)
arrow("M100 166V188", RED)
arrow("M300 100V122", BLUE)
arrow("M300 166V188", BLUE)
arrow("M100 232L156 276", RED)
arrow("M300 232L244 276", BLUE)
text(66, 262, "platelet plug", "middle", size=11)
text(326, 262, "fibrin", "middle", size=11)
box(110, 278, 180, 34, INK, "#eee")
text(200, 300, "THROMBUS", "middle", bold=True)
box(110, 352, 180, 42, GREEN)
text(200, 369, "plasmin", "middle", bold=True, size=11)
text(200, 385, "+ alteplase", "middle", GREEN, size=11)
arrow("M200 352V316", GREEN, 2.2)
text(210, 338, "cuts fibrin", c=GREEN, size=11)
text(14, 418, "− inhibits   + promotes", size=11)
X = lambda t: 452 + 210 * t / 120
Y = lambda s: 320 - 2.5 * s
text(424, 22, "Clotting factor left (%)", bold=True, size=13)
text(424, 40, "synthesis cut to 20 % at time 0", size=11)
path("M452 70V320H662")
for s in range(0, 101, 20):
    path(f"M448 {round(Y(s))}H452")
    text(444, Y(s) + 4, s, "end", size=11)
for d in range(6):
    path(f"M{round(X(24 * d))} 320V324")
    text(X(24 * d), 338, d, "middle", size=11)
text(557, 358, "days", "middle")
path(f"M452 {round(Y(20))}H662", OCHRE, 1.5, "none", "2 3")
f = lambda t, T: 20 + 80 * 2 ** (-t / T)
curve([(X(t), Y(f(t, 6))) for t in range(0, 121, 3)], BLUE)
curve([(X(t), Y(f(t, 60))) for t in range(0, 121, 6)], RED, 2.2, "8 4")
text(566, 146, "half-life 60 h", c=RED)
text(500, 238, "half-life 6 h", c=BLUE)
text(658, 288, "new steady level", "end", OCHRE, size=11)
text(424, 385, "Half-lives rounded, for illustration", size=11)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

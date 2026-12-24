"""One PCR cycle, and computed real-time PCR curves for three starting amounts.

Right panel: each cycle N -> N*(1 + (1 - N/K)), i.e. doubling that fades towards a plateau K = 1e11
copies; threshold at 1e10 copies (10 % of the plateau). The model and K are illustrative.
Used by content/microbiology/laboratory-microbiology/pcr-in-diagnostic-microbiology.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/laboratory-microbiology/pcr-cycle-and-curves.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 390
K, NT = 1e11, 1e10
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
     f'stroke-linejoin="round" stroke-linecap="round">']


def path(d, color=INK, w=1.8, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{extra}/>')


def text(x, y, s, anchor="start", bold=False, color=INK, size=11):
    b = ' font-weight="bold"' if bold else ""
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}"{b}>{s}</text>')


def down(y):
    path(f"M95 {y}v18m-5 -7l5 7l5 -7", INK, 1.8)


# left: one cycle
text(16, 22, "One cycle", bold=True, size=13)
X0, X1 = 30, 160
path(f"M{X0} 48H{X1}", BLUE, 4)
path(f"M{X0} 60H{X1}", OCHRE, 4)
path("M" + "M".join(f"{x} 51v6" for x in range(38, 160, 12)), INK, 1)
text(174, 58, "target DNA")
down(68)
path(f"M{X0} 104H{X1}", BLUE, 4)
path(f"M{X0} 130H{X1}", OCHRE, 4)
text(174, 112, "1 Denature, 95 °C", bold=True)
text(174, 127, "strands separate")
down(138)
path(f"M{X0} 174H{X1}", BLUE, 4)
path("M160 184H130", RED, 5)
path("M30 202H60", RED, 5)
path(f"M{X0} 212H{X1}", OCHRE, 4)
text(174, 186, "2 Anneal, 50 to 65 °C", bold=True)
text(174, 201, "primers bind")
down(220)
path(f"M{X0} 258H{X1}", BLUE, 4)
path("M130 268H40m7 -5l-7 5l7 5", OCHRE, 4)
path("M160 268H130", RED, 5)
path("M60 292H150m-7 -5l7 5l-7 5", BLUE, 4)
path("M30 292H60", RED, 5)
path(f"M{X0} 302H{X1}", OCHRE, 4)
text(174, 272, "3 Extend, 72 °C", bold=True)
text(174, 287, "polymerase copies")
text(16, 336, "Two double strands; after n cycles,")
text(16, 351, "up to 2 to the power n.")
path("M318 14V376", "#b9b0a4", 1)

# right: curves
L, R, T, B = 380, 680, 50, 320


def px(n):
    return round(L + (R - L) * n / 40)


def py(f):
    return round(B - (B - T) * f / 1.1)


text(334, 22, "Real-time signal, computed", bold=True, size=13)
path(f"M{L} {T - 8}V{B}H{R}", INK, 1.6)
for n in range(0, 41, 10):
    path(f"M{px(n)} {B}v5", INK, 1.4)
    text(px(n), B + 19, n, "middle")
text((L + R) // 2, B + 38, "cycle number", "middle", size=12)
for f, s in ((0, "0"), (0.5, "50"), (1, "100")):
    path(f"M{L} {py(f)}h-5", INK, 1.4)
    text(L - 9, py(f) + 4, s, "end")
o.append(f'<text transform="translate(343 {(T + B) // 2}) rotate(-90)" text-anchor="middle" '
         f'font-size="12">signal (% of plateau)</text>')
path(f"M{L} {py(NT / K)}H{R}", INK, 1.4, ' stroke-dasharray="6 5"')
text(L + 6, py(NT / K) - 6, "threshold")
for n0, color, dash, lab in ((1e6, BLUE, "", "1,000,000"), (1e3, OCHRE, ' stroke-dasharray="9 4"', "1000"),
                             (10, RED, ' stroke-dasharray="2 5"', "10")):
    N, pts, ct = n0, [(0, n0)], None
    for n in range(1, 41):
        M = N * (2 - N / K)
        if ct is None and M >= NT:
            ct = n - 1 + (NT - N) / (M - N)     # linear interpolation within the cycle
        N = M
        pts.append((n, N))
    path("M" + "L".join(f"{px(n)} {py(v / K)}" for n, v in pts), color, 2.6, dash)
    x = round(L + (R - L) * ct / 40)
    o.append(f'<circle cx="{x}" cy="{py(NT / K)}" r="4" fill="{color}"/>')
    text(x + 8, py(NT / K) + 17, f"{ct:.0f}", "start", True, color)
    half = next(n for n, v in pts if v / K > 0.5)
    text(px(half) + 2, T - 6, lab, "middle", True, color)
    print(lab, round(ct, 2))
text(334, 378, "Above the curves: starting copies. At the dots: Ct")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

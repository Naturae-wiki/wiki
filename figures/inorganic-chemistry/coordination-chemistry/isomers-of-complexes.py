"""Stereoisomers of complexes. Top: trans and the two mirror-image cis forms of [CoCl2(en)2]+ (N-arc-N is
ethylenediamine). Bottom: fac and mer [CoCl3(NH3)3], cis and trans [PtCl2(NH3)2].
Used by content/inorganic-chemistry/coordination-chemistry/isomerism-in-complexes.md"""
import sys
from math import hypot
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 470)
POS = {"T": (0, 1.05, 1), "B": (0, -1.05, 1), "BL": (-0.92, 0.45, "hash"), "BR": (0.92, 0.45, "hash"),
       "FL": (-0.92, -0.45, "wedge"), "FR": (0.92, -0.45, "wedge")}   # opposite pairs: T-B, BL-FR, BR-FL


def complex_(x, y, metal, lig, scale, en=()):
    keys = list(lig)
    atoms = [(metal, 0, 0)] + [(lig[k], *POS[k][:2]) for k in keys]
    col = {0: BLUE} | {i + 1: RED for i, k in enumerate(keys) if lig[k] == "Cl"}
    p = fig.molecule(atoms, [(0, i + 1, POS[k][2]) for i, k in enumerate(keys) if POS[k][2] != "hash"],
                     x, y, scale, 15, colors=col)
    for i, k in enumerate(keys):          # hashed bonds as one compact path each
        if POS[k][2] == "hash":
            (x0, y0), (x1, y1) = p[0], p[i + 1]
            d = hypot(x1 - x0, y1 - y0)
            u, v, s = (x1 - x0) / d, (y1 - y0) / d, ""
            for j in range(1, 7):
                r, h = 10 + j / 6 * (d - 20), 0.11 * scale * j / 6
                s += f"M{x0+r*u-h*v:.1f},{y0+r*v+h*u:.1f}L{x0+r*u+h*v:.1f},{y0+r*v-h*u:.1f}"
            fig.raw(f'<path d="{s}" stroke="{INK}" stroke-width="1.4"/>')
    for a, b in en:
        (x1, y1), (x2, y2) = p[1 + keys.index(a)], p[1 + keys.index(b)]
        cx, cy = x + 2.15 * ((x1 + x2) / 2 - x), y + 2.15 * ((y1 + y2) / 2 - y)
        e = []
        for u, v in ((x1, y1), (x2, y2)):
            d = hypot(cx - u, cy - v)
            e.append((u + 11 * (cx - u) / d, v + 11 * (cy - v) / d))
        fig.raw(f'<path d="M{e[0][0]:.1f},{e[0][1]:.1f}Q{cx:.1f},{cy:.1f} {e[1][0]:.1f},{e[1][1]:.1f}" '
                f'fill="none" stroke="{INK}" stroke-width="2"/>')


N, C = "N", "Cl"
fig.text(330, 22, "[CoCl_2(en)_2]^+: three stereoisomers", 15, weight="bold")
complex_(110, 128, "Co", dict(T=C, B=C, BL=N, FL=N, BR=N, FR=N), 58, [("BL", "FL"), ("BR", "FR")])
complex_(345, 128, "Co", dict(T=N, BL=N, B=N, FL=N, BR=C, FR=C), 58, [("T", "BL"), ("B", "FL")])
complex_(545, 128, "Co", dict(T=N, BR=N, B=N, FR=N, BL=C, FL=C), 58, [("T", "BR"), ("B", "FR")])
fig.line(445, 45, 445, 215, INK, 1.4, "6 5")
fig.text(445, 232, "mirror", 13)
fig.text(110, 232, "trans, achiral", 14)
fig.text(345, 232, "cis", 14)
fig.text(545, 232, "cis, mirror image", 14)
A, L = "NH_3", "<H_3N"
fig.line(20, 250, 640, 250, "#d8d0c0", 1)
complex_(90, 350, "Co", dict(T=C, BR=C, FR=C, B=A, BL=L, FL=L), 54)
complex_(255, 350, "Co", dict(T=C, B=C, FR=C, BR=A, BL=L, FL=L), 54)
complex_(420, 350, "Pt", dict(BR=C, FR=C, BL=L, FL=L), 54)
complex_(575, 350, "Pt", dict(BR=C, FL=C, BL=L, FR=A), 54)
for x, s in ((90, "fac"), (255, "mer"), (420, "cis"), (575, "trans")):
    fig.text(x, 455, s, 14)
fig.text(172, 276, "[CoCl_3(NH_3)_3]", 15, weight="bold")
fig.text(497, 276, "[PtCl_2(NH_3)_2]", 15, weight="bold")
fig.save(__file__)

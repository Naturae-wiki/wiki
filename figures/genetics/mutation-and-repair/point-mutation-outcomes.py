"""Outcomes of all 549 single-base changes of the 61 sense codons of the standard code, by codon
position and by kind (transition or transversion). Used by genetics/mutation-and-repair/point-mutations.
"""
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE, PAPER

B = "TCAG"
AA = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODE = {a + b + c: AA[16 * i + 4 * j + k] for i, a in enumerate(B) for j, b in enumerate(B) for k, c in enumerate(B)}
PARTNER = {"A": "G", "G": "A", "C": "T", "T": "C"}

n = Counter()
for codon, aa in CODE.items():
    if aa == "*":
        continue
    for p in range(3):
        for b in B:
            if b == codon[p]:
                continue
            new = CODE[codon[:p] + b + codon[p + 1:]]
            kind = "transition" if PARTNER[codon[p]] == b else "transversion"
            n[p, kind, "syn" if new == aa else "non" if new == "*" else "mis"] += 1
assert sum(n.values()) == 549

fig = Svg(660, 350)
X0, W, Y0, ROW, H = 200, 400, 62, 40, 24
STYLE = {"syn": (PAPER, INK), "mis": (BLUE, PAPER), "non": (RED, RED)}
for x, key, label in ((200, "syn", "silent"), (300, "mis", "missense"), (420, "non", "nonsense")):
    fig.rect(x, 18, 14, 14, fill=STYLE[key][0], width=1.2)
    fig.text(x + 20, 30, label, 14, anchor="start")
y = Y0
for p in range(3):
    fig.text(14, y + ROW - 3, f"Base {p + 1}", 15, anchor="start", weight="bold")
    for kind in ("transition", "transversion"):
        tot = sum(n[p, kind, k] for k in STYLE)
        fig.text(X0 - 8, y + 17, kind, 14, anchor="end")
        x = X0
        for k in ("syn", "mis", "non"):
            w = W * n[p, kind, k] / tot
            if w == 0:
                continue
            fig.rect(x, y, w, H, fill=STYLE[k][0], width=1.2)
            if k != "non" and w > 30:
                fig.text(x + w / 2, y + 17, str(n[p, kind, k]), 14, STYLE[k][1])
            elif k == "syn":
                fig.text(x + w / 2, y + 17, str(n[p, kind, k]), 14, INK)
            x += w
        fig.text(X0 + W + 8, y + 17, str(n[p, kind, "non"]), 14, RED, anchor="start", weight="bold")
        y += 30
    y += 18
base = y - 10
fig.line(X0, base, X0 + W, base)
for t in range(0, 101, 25):
    fig.line(X0 + W * t / 100, base, X0 + W * t / 100, base + 5)
    fig.text(X0 + W * t / 100, base + 20, f"{t}%", 13)
fig.text(X0 + W / 2, base + 40, "share of the possible changes (61 transitions or 122 transversions per base)", 13)
fig.save(__file__)

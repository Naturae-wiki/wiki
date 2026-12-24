"""The standard genetic code as a table, computed from the 64-letter string in the order U, C, A, G.

Used by content/biochemistry/molecular-genetics/genetic-code-and-translation.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

B = "UCAG"
AA = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
NAME = dict(F="Phe", L="Leu", S="Ser", Y="Tyr", C="Cys", W="Trp", P="Pro", H="His", Q="Gln", R="Arg",
            I="Ile", M="Met", T="Thr", N="Asn", K="Lys", V="Val", A="Ala", D="Asp", E="Glu", G="Gly")
NAME["*"] = "stop"
code = {a + b + c: AA[16 * i + 4 * j + k] for i, a in enumerate(B) for j, b in enumerate(B) for k, c in enumerate(B)}

fig = Svg(660, 442, font=13)
X0, Y0, W, H, R = 62, 52, 140, 90, 20
fig.text(X0 + 2 * W, 18, "second base", 13, weight="bold")
fig.text(8, 40, "first", 13, anchor="start", weight="bold")
fig.text(652, 40, "third", 13, anchor="end", weight="bold")
for j, b in enumerate(B):
    fig.text(X0 + W * (j + 0.5), 42, b, 16, weight="bold")
for i, a in enumerate(B):
    fig.text(34, Y0 + H * (i + 0.5) + 5, a, 16, weight="bold")
    for k, c in enumerate(B):
        fig.text(636, Y0 + H * i + 20 + R * k, c, 13)
    for j, b in enumerate(B):
        x, y = X0 + W * j, Y0 + H * i
        box = [code[a + b + c] for c in B]
        fig.rect(x, y, W, H, fill="#dfeadb" if len(set(box)) == 1 else "none", stroke="#8a8371", width=1)
        k = 0
        while k < 4:                       # one label for each run of equal amino acids
            m = k
            while m + 1 < 4 and box[m + 1] == box[k]:
                m += 1
            for n in range(k, m + 1):
                fig.text(x + 34, y + 20 + R * n, a + b + B[n], 13)
            s = box[k]
            col, bold = (RED, "bold") if s == "*" else (BLUE, "bold") if s == "M" else (INK, None)
            fig.line(x + 60, y + 9 + R * k, x + 60, y + 22 + R * m, col, 1.4)
            fig.text(x + 72, y + 20 + R * (k + m) / 2, NAME[s] + (" (start)" if s == "M" else ""), 13, col, "start", bold)
            k = m + 1
fig.rect(62, 420, 16, 14, fill="#dfeadb", stroke="#8a8371", width=1)
fig.text(84, 432, "the third base makes no difference (8 boxes of 16)", 13, anchor="start")
fig.save(__file__)
from collections import Counter
if __name__ == "__main__" and "-v" in sys.argv:
    print(Counter(AA), sum(len({code[a + b + c] for c in B}) == 1 for a in B for b in B))
    syn = [sum(code[x[:p] + n + x[p + 1:]] == code[x] for x in code if code[x] != "*" for n in B if n != x[p]) for p in range(3)]
    print("synonymous single changes by position", syn, "of", 61 * 3)
    print([code[x] for x in ("AUG", "GCU", "UCA", "GAU", "UAA", "UGG", "CUU", "CAG", "AUU")])

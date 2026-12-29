"""Top: a gene with three enhancers, intact, with one enhancer deleted, and with a damaged coding sequence.
Bottom: frequency of the two mutant alleles under selection, odds multiplied each generation by relative fitness;
benefit of losing the structure 2 %, cost of losing the protein elsewhere 10 % (illustrative values).
Used by developmental-biology/growth-and-form/evolutionary-developmental-biology.
"""
import sys
from math import log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

P0, B, C = 0.001, 0.02, 0.10
W_ENH, W_COD = 1 + B, (1 + B) * (1 - C)


def freq(w, n):
    odds = P0 / (1 - P0) * w ** n
    return odds / (1 + odds)


fig = Svg(660, 490, font=13)
ORG = (("pelvis", RED), ("jaw", GREEN), ("pituitary", OCHRE))
fig.text(12, 22, "One gene, three switches", size=14, weight="bold", anchor="start")
fig.text(515, 22, "working protein in", weight="bold")
for i, (name, lost, broken) in enumerate((("intact", None, False), ("enhancer deleted", 0, False),
                                          ("protein damaged", None, True))):
    y = 58 + 46 * i
    fig.text(12, y + 5, name, anchor="start")
    fig.line(130, y, 410, y)
    for k, (o, col) in enumerate(ORG):
        x = 142 + 58 * k
        if k == lost:
            fig.rect(x, y - 11, 44, 22, fill="#fbf8f2", stroke=col, width=1.4)
            fig.line(x + 4, y - 7, x + 40, y + 7, col)
            fig.line(x + 4, y + 7, x + 40, y - 7, col)
        else:
            fig.rect(x, y - 11, 44, 22, fill=col, stroke=col)
            fig.text(x + 22, y + 5, o[:3], color="#fbf8f2", weight="bold")
        on = k != lost and not broken
        fig.text(450 + 70 * k, y + 5, o if on else "none", color=col if on else INK, italic=not on)
    fig.rect(322, y - 13, 78, 26, fill="#d9d2c4", stroke=RED if broken else INK, width=2.4 if broken else 1.5)
    fig.text(361, y + 5, "damaged" if broken else "coding", weight="bold" if broken else None)

X0, W, BASE, H = 70, 400, 430, 200
NG = 800
fig.text(12, 204, "Fate of the two mutant alleles where losing the pelvis is an advantage", size=14, weight="bold", anchor="start")
px = lambda n: X0 + W * n / NG
py = lambda p: BASE - H * (log10(p) + 5) / 5
fig.line(X0, BASE, X0 + W, BASE)
fig.line(X0, BASE, X0, py(1))
for v, s in ((1e-5, "0.00001"), (1e-4, "0.0001"), (1e-3, "0.001"), (1e-2, "0.01"), (0.1, "0.1"), (1, "1")):
    fig.line(X0 - 5, py(v), X0, py(v))
    fig.text(X0 - 8, py(v) + 4, s, anchor="end")
for n in range(0, NG + 1, 200):
    fig.line(px(n), BASE, px(n), BASE + 5)
    fig.text(px(n), BASE + 19, str(n))
fig.text(X0 + W / 2, BASE + 42, "generations (frequency on a logarithmic scale)")
fig.path([(px(NG * i / 80), py(freq(W_ENH, NG * i / 80))) for i in range(81)], RED, 2.4)
nend = log(1e-5 / P0) / log(W_COD)
fig.path([(px(nend * i / 40), py(freq(W_COD, nend * i / 40))) for i in range(41)], BLUE, 2.4, "7 4")
fig.text(484, py(1) + 5, "enhancer deleted", color=RED, anchor="start")
fig.text(484, py(1) + 23, "relative fitness 1.02", color=RED, anchor="start")
fig.text(px(nend) + 12, py(4e-5), "protein damaged", color=BLUE, anchor="start")
fig.text(px(nend) + 12, py(4e-5) + 18, f"relative fitness {W_COD:.3f}", color=BLUE, anchor="start")
fig.save(__file__)

if __name__ == "__main__":
    for q in (0.5, 0.99):
        print("generations to", q, log(q / (1 - q) * (1 - P0) / P0) / log(W_ENH))
    print("coding fitness", W_COD, "to 1e-5", nend, "break-even cost", B / (1 + B))

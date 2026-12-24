"""Probability axioms: events on two dice, and Bayes' theorem as counts.

(a) The 36 equally likely outcomes of two fair dice. A = "sum is 7" (dots), B = "first die
    shows 5 or 6" (shaded columns). Counting cells gives P(A) = 6/36, P(B) = 12/36,
    P(A and B) = 2/36 and P(A or B) = 6/36 + 12/36 - 2/36 = 16/36. Also P(A | B) = 2/12 =
    P(A), so these two events are independent.
(b) The detector example of the page as expected counts in 10,000 samples: P(S) = 0.01,
    P(+ | S) = 0.95, P(+ | not S) = 0.02. Of the 95 + 198 = 293 flagged samples, 95 carry
    the isotope, so P(S | +) = 95/293 = 0.324.
Used by content/probability-and-statistics/probability/probability-axioms.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/probability-and-statistics/probability/dice-events-and-bayes-tree.py
"""
from fractions import Fraction
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", weight=""):
    w = f' font-weight="{weight}"' if weight else ""
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{w}>{s}</text>')


# (a) two dice
outcomes = [(i, j) for i in range(1, 7) for j in range(1, 7)]
A = {o for o in outcomes if sum(o) == 7}
B = {o for o in outcomes if o[0] >= 5}
P = lambda E: Fraction(len(E), 36)
assert P(A | B) == P(A) + P(B) - P(A & B) == Fraction(16, 36)
assert P(A & B) / P(B) == P(A)

X0, Y0, S = 66, 50, 30                       # grid origin (top-left) and cell size
text(180, 28, "(a) two dice: A = sum 7, B = first die 5 or 6", size=13)
for (i, j) in outcomes:
    x, y = X0 + (i - 1) * S, Y0 + (6 - j) * S
    fill = BLUE if (i, j) in B else "none"
    out.append(f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="{fill}" fill-opacity="0.22" '
               f'stroke="{INK}" stroke-width="0.8"/>')
    if (i, j) in A:
        ring = f' stroke="{INK}" stroke-width="2"' if (i, j) in B else ""
        out.append(f'<circle cx="{x + S / 2}" cy="{y + S / 2}" r="8" fill="{RED}"{ring}/>')
for k in range(1, 7):
    text(X0 + (k - 0.5) * S, Y0 + 6 * S + 16, str(k))
    text(X0 - 10, Y0 + (6 - k) * S + S / 2 + 4, str(k), anchor="end")
text(X0 + 3 * S, Y0 + 6 * S + 34, "first die", size=13)
out.append(f'<text x="{X0 - 30}" y="{Y0 + 3 * S}" fill="{INK}" font-size="13" text-anchor="middle" '
           f'transform="rotate(-90 {X0 - 30} {Y0 + 3 * S})">second die</text>')
tx = X0 + 6 * S + 18
for n, (line, colour) in enumerate((
        (f"P(A) = {len(A)}/36  (dots)", RED),
        (f"P(B) = {len(B)}/36  (shaded)", BLUE),
        (f"P(A and B) = {len(A & B)}/36  (ringed)", INK),
        (f"P(A or B) = {len(A | B)}/36", INK),
        ("   = 6/36 + 12/36 \u2212 2/36", INK),
        (f"P(A | B) = 2/12 = 1/6 = P(A)", INK),
        ("so A and B are independent", INK))):
    text(tx, Y0 + 22 + n * 21, line, colour, 12, "start")

# (b) Bayes as counts
N, PS, SENS, FALSE = 10000, 0.01, 0.95, 0.02
nS = round(N * PS); nC = N - nS
tp, fn = round(nS * SENS), nS - round(nS * SENS)
fp, tn = round(nC * FALSE), nC - round(nC * FALSE)
post = tp / (tp + fp)


def box(x, y, label, colour=INK, w=96, bold=False):
    out.append(f'<rect x="{x - w / 2:.0f}" y="{y - 14}" width="{w}" height="26" rx="5" fill="white" '
               f'stroke="{colour}" stroke-width="{2 if bold else 1.2}"/>')
    text(x, y + 4, label, colour, 12, weight="bold" if bold else "")


def edge(x1, y1, x2, y2, label, lx, ly, anchor="middle"):
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="1"/>')
    text(lx, ly, label, INK, 11, anchor)


text(575, 28, "(b) Bayes' theorem as counts", size=13)
box(575, 62, f"{N:,} samples")
edge(575, 75, 505, 118, "P(S) = 0.01", 530, 96, "end")
edge(575, 75, 645, 118, "0.99", 620, 96, "start")
box(505, 131, f"{nS} isotope", OCHRE)
box(645, 131, f"{nC:,} clean")
edge(505, 144, 470, 192, "0.95", 478, 170, "end")
edge(505, 144, 530, 192, "0.05", 528, 170, "start")
edge(645, 144, 615, 192, "0.02", 620, 170, "end")
edge(645, 144, 680, 192, "0.98", 672, 170, "start")
box(468, 205, f"{tp} +", RED, 62, True)
box(532, 205, f"{fn} \u2212", INK, 54)
box(612, 205, f"{fp} +", RED, 62, True)
box(682, 205, f"{tn:,} \u2212", INK, 70)
text(575, 252, f"flagged (+): {tp} + {fp} = {tp + fp}", RED, 12)
text(575, 272, f"P(S | +) = {tp}/{tp + fp} = {post:.3f}", RED, 13, weight="bold")
text(575, 292, "most positives come from the many clean samples", INK, 12)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")

if __name__ == "__main__":
    print(len(A), len(B), len(A & B), len(A | B), tp, fn, fp, tn, post)

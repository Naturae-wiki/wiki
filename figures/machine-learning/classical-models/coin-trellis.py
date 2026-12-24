"""Viterbi trellis of the fair/biased coin example (tosses H, H, T).
Used by machine-learning/classical-models/hidden-markov-models."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, BLUE, PALE

obs, S = "HHT", "FB"
move = {"F": {"F": .8, "B": .2}, "B": {"F": .2, "B": .8}}
emit = {"F": {"H": .5, "T": .5}, "B": {"H": .9, "T": .1}}
cols, back = [{s: .5 * emit[s][obs[0]] for s in S}], []
for o in obs[1:]:
    p = {j: max(S, key=lambda i: cols[-1][i] * move[i][j]) for j in S}
    cols.append({j: cols[-1][p[j]] * move[p[j]][j] * emit[j][o] for j in S})
    back.append(p)
path = [max(S, key=cols[-1].get)]
for p in reversed(back):
    path.insert(0, p[path[0]])

d = Diagram(640, 300)
X, Y = [170, 350, 530], {"F": 110, "B": 220}
for s, name in (("F", "fair (F)"), ("B", "biased (B)")):
    d.text(20, Y[s], name, anchor="start", bold=True)
for t, o in enumerate(obs):
    d.text(X[t], 35, f"toss {t + 1}: {o}", bold=True)
    if t:
        for i in S:
            for j in S:
                on = back[t - 1][j] == i
                d.edge((X[t - 1], Y[i]), (X[t], Y[j]), r=33, arrow=True,
                       color=BLUE if on else GREY, lw=3 if on else 1, dash=None if on else "4 4")
                if i == j:
                    d.text((X[t - 1] + X[t]) / 2, Y[i] + (-14 if i == "F" else 14), move[i][j], size=13)
                else:
                    f = .3
                    x = X[t - 1] + f * 180
                    y = Y[i] + f * (Y[j] - Y[i])
                    d.text(x + 16, y + (-9 if i == "F" else 9), move[i][j], size=12)
    for s in S:
        win = path[t] == s
        d.node(X[t], Y[s], f"{cols[t][s]:.4g}", r=32, double=win, fill=PALE["blue"] if win else "#ffffff", size=13)
d.text(320, 282, "thick: best predecessor;  dashed: other moves;  double ring: best path", size=13)
d.save(__file__)

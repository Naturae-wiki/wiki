"""Two-phase commit with a crash of the coordinator after its commit record; times are computed from
the delays. Used by computer-networks/distributed-systems/two-phase-commit."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

MSG, DISK, RESTART = 10, 2, 60
prepared = MSG + DISK
votes = prepared + MSG
record = votes + DISK
decision = RESTART + MSG
done = decision + DISK
X, U = 90, 7.6
Y = {"A": 90, "C": 190, "B": 290}


def at(t):
    return X + t * U


d = Diagram(760, 390)
for s, y in Y.items():
    d.text(X - 24, y, s, size=16, bold=True, anchor="end")
    if s == "C":
        d.line([(at(0), y), (at(record), y)], lw=2)
        d.line([(at(RESTART), y), (at(84), y)], lw=2)
    else:
        d.line([(at(0), y), (at(84), y)], lw=2)
        d.box(at(prepared), y - 11, (decision - prepared) * U, 22, "in doubt, locks held", fill=PALE["ochre"], size=13)
for s in "AB":
    y, sign = Y[s], -1 if s == "A" else 1
    c, p = Y["C"] + sign * 3, y - sign * 13
    for t0, t1, a, b, col in ((0, MSG, c, y - sign * 3, INK), (prepared, votes, p, c, BLUE),
                              (RESTART, decision, c, p, GREEN), (done, done + MSG, y - sign * 3, c, INK)):
        d.line([(at(t0), a), (at(t1), b)], color=col, arrow=True)
    d.text(at(5) - 8, (y + Y["C"]) / 2, "prepare", size=13, anchor="end")
    d.text(at(17) + 10, (y + Y["C"]) / 2 + sign * 4, "yes", size=13, color=BLUE, anchor="start")
    d.text(at(65) - 10, (y + Y["C"]) / 2, "commit", size=13, color=GREEN, anchor="end")
    d.text(at(77) + 10, (y + Y["C"]) / 2, "ack", size=13, anchor="start")
d.text(at(record), Y["C"], "×", size=24, color=RED, bold=True)
d.text(at(record) + 14, Y["C"] - 9, "commit record written,", size=13, color=RED, anchor="start")
d.text(at(record) + 14, Y["C"] + 9, "then C crashes", size=13, color=RED, anchor="start")
d.text(at(RESTART) - 8, Y["C"], "restart", size=13, anchor="end")
d.text(at(42), 24, f"in doubt from {prepared} ms to {decision} ms: {decision - prepared} ms", size=14, bold=True)
d.line([(at(prepared), 62), (at(prepared), 48), (at(decision), 48), (at(decision), 62)], color=OCHRE)
d.line([(at(0), 344), (at(84), 344)])
for t in range(0, 81, 10):
    d.line([(at(t), 344), (at(t), 349)])
    d.text(at(t), 360, f"{t} ms" if t == 80 else t, size=12)
d.save(__file__)

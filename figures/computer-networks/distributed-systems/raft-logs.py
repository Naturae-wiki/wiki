"""Logs of five Raft servers after the leader S1 crashes: committed entries, and the votes each
surviving server can collect, computed from the comparison of logs.
Used by computer-networks/distributed-systems/consensus."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

LOGS = {"S1": [1, 1, 2, 2, 2], "S2": [1, 1, 2, 2], "S3": [1, 1, 2, 2], "S4": [1, 1, 2], "S5": [1, 1]}
CRASHED = "S1"
COL = {1: PALE["blue"], 2: PALE["ochre"]}
MAJ = len(LOGS) // 2 + 1

rank = lambda s: (LOGS[s][-1], len(LOGS[s]))       # last term, then length
committed = max(i for i in range(1, 6) if sum(len(l) >= i for l in LOGS.values()) >= MAJ)

d = Diagram(760, 330)
X, Y, W, H = 150, 62, 56, 34
d.text(X + 2.5 * W, 16, "log entries (number = term)", size=14, bold=True)
for i in range(5):
    d.text(X + (i + .5) * W, 42, i + 1, size=13, color=GREY)
d.text(X - 16, 42, "position", size=13, color=GREY, anchor="end")
d.text(590, 16, "could it lead term 3?", size=14, bold=True)
for r, (s, log) in enumerate(LOGS.items()):
    y = Y + r * 46
    d.text(X - 16, y + H / 2, s + (" (crashed)" if s == CRASHED else ""), size=14, bold=s != CRASHED, anchor="end")
    for i, t in enumerate(log):
        d.box(X + i * W, y, W, H, t, fill=COL[t], stroke=GREY if s == CRASHED else INK, dash="4 3" if s == CRASHED else None)
    if s != CRASHED:
        votes = [v for v in LOGS if v != CRASHED and rank(v) <= rank(s)]
        ok = len(votes) >= MAJ
        d.text(480, y + H / 2, f"{len(votes)} of 5 votes: {', '.join(votes)}", size=13, anchor="start")
        d.text(735, y + H / 2, "yes" if ok else "no", size=14, bold=True, color=GREEN if ok else RED, anchor="end")
xb = X + committed * W
d.line([(xb, 52), (xb, Y + 5 * 46)], color=RED, lw=2.5, dash="7 4")
d.text(xb - 8, Y + 5 * 46 + 14, "stored by a majority, committed", size=12, color=RED, anchor="end")
d.text(xb + 8, Y + 5 * 46 + 14, "only on S1", size=12, color=RED, anchor="start")
d.save(__file__)

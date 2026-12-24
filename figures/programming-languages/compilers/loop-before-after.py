"""Control-flow graph of a small loop before and after optimisation, with the live variables at the
entry of each block (computed here) and the instruction counts of both versions (by running them).
Used by programming-languages/compilers/code-optimisation."""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, BLUE

BEFORE = {"B1": ["s = 0", "i = 0"], "B2": ["if i >= n goto B4"],
          "B3": ["k = 2 * 3", "t = w * h", "u = t * k", "s = s + u", "v = w * h", "s = s + v",
                 "i = i + 1", "goto B2"], "B4": ["return s"]}
AFTER = {"B1": ["s = 0", "i = 0", "t = w * h", "u = t * 6"], "B2": ["if i >= n goto B4"],
         "B3": ["s = s + u", "s = s + t", "i = i + 1", "goto B2"], "B4": ["return s"]}
SUCC = {"B1": ["B2"], "B2": ["B3", "B4"], "B3": ["B2"], "B4": []}


def names(text):
    return set(re.findall(r"\b[a-z]\b", text))


def live_in(blocks):
    live = {b: set() for b in blocks}
    while True:
        old = {b: set(v) for b, v in live.items()}
        for b in reversed(list(blocks)):
            now = set().union(*(live[s] for s in SUCC[b]))
            for ins in reversed(blocks[b]):
                m = re.match(r"([a-z]) = (.*)", ins)
                now = (now - {m[1]}) | names(m[2]) if m else now | names(ins)
            live[b] = now
        if live == old:
            return live


def run(blocks, env):
    env, b, steps = dict(env), "B1", 0
    while True:
        nxt = {"B1": "B2", "B2": "B3"}.get(b)
        for ins in blocks[b]:
            steps += 1
            if ins.startswith("return"):
                return env["s"], steps
            if ins.startswith("goto"):
                nxt = "B2"
            elif ins.startswith("if"):
                if env["i"] >= env["n"]:
                    nxt = "B4"
            else:
                x, e = ins.split(" = ")
                env[x] = eval(e, {}, env)
        b = nxt


for n in range(6):
    a, c = run(BEFORE, dict(n=n, w=4, h=5)), run(AFTER, dict(n=n, w=4, h=5))
    assert a[0] == c[0] == 140 * n and a[1] == 9 * n + 4 and c[1] == 5 * n + 6

d = Diagram(760, 495)
for ox, title, blocks in ((20, "(a) Before", BEFORE), (400, "(b) After", AFTER)):
    d.text(ox, 18, title, anchor="start", bold=True)
    live, y, W, X = live_in(blocks), 60, 190, ox + 60
    spots = {}
    for b, code in blocks.items():
        h = 20 * len(code) + 12
        d.box(X, y, W, h, fill=PALE["blue"] if b == "B3" else "#ffffff")
        for k, ins in enumerate(code):
            d.text(X + 12, y + 16 + 20 * k, ins, anchor="start", mono=True, size=14)
        d.text(X + W - 8, y + 14, b, anchor="end", bold=True, size=13) if b != "B2" else \
            d.text(X + W + 8, y + 16, b, anchor="start", bold=True, size=13)
        d.text(X + W / 2 + 10, y - 13, "live: " + " ".join(sorted(live[b])), anchor="start", size=13, color=BLUE)
        spots[b] = (y, y + h)
        y += h + 44
    mid = X + W / 2
    d.line([(mid, 34), (mid, 60)], arrow=True)
    d.line([(mid, spots["B1"][1]), (mid, spots["B2"][0])], arrow=True)
    d.line([(mid, spots["B2"][1]), (mid, spots["B3"][0])], arrow=True)
    lx, rx = X - 28, X + W + 34
    y3, y2 = spots["B3"][1] - 16, sum(spots["B2"]) / 2
    d.line([(X, y3), (lx, y3), (lx, y2), (X, y2)], arrow=True)
    y4 = sum(spots["B4"]) / 2
    d.line([(X + W, y2 + 10), (rx, y2 + 10), (rx, y4), (X + W, y4)], arrow=True)
d.save(__file__)

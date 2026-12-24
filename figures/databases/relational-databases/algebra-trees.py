"""Two equivalent expression trees for the same query on the library relations; the number of
tuples on every edge is computed by evaluating the operators.
Used by databases/relational-databases/relational-algebra."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

sys.path.insert(0, str(Path(__file__).parent))
sys.dont_write_bytecode = True
import importlib
data = importlib.import_module("library-relations")


def rel(r):
    return {frozenset(zip(r[0], t)) for t in r[1]}


def join(r, s):
    out = set()
    for a in r:
        for b in s:
            x, y = dict(a), dict(b)
            if all(x[k] == y[k] for k in x.keys() & y.keys()):
                out.add(a | b)
    return out


M, B, L = rel(data.MEMBER), rel(data.BOOK), rel(data.LOAN)
sel = lambda r, **c: {t for t in r if all(dict(t)[k] == v for k, v in c.items())}
proj = lambda r, *a: {frozenset((k, v) for k, v in t if k in a) for t in r}

d = Diagram(780, 440)


def draw(positions, edges):
    for a, b in edges:
        (x0, y0, _, n), (x1, y1, _, _) = positions[a], positions[b]
        d.line([(x0, y0 - 16), (x1, y1 + 16)])
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        slant = x0 != x1
        d.text(mx + (12 if x0 >= x1 else -12), my - 8 * slant, n, size=13, bold=True, color=RED, anchor="start" if x0 >= x1 else "end")
    for x, y, s, n in positions.values():
        w = max(48, 7.6 * len(s) + 14)
        base = s in ("Member", "Loan", "Book")
        d.box(x - w / 2, y - 16, w, 32, s, fill=PALE["blue"] if base else "#ffffff", r=4, size=14)


ML = join(M, L); MLB = join(ML, B); S = sel(MLB, city="Turin", title="Emma")
draw({"p": (200, 60, "π name", len(proj(S, "name"))), "s": (200, 135, "σ city = Turin and title = Emma", len(S)),
      "j2": (200, 215, "join", len(MLB)), "j1": (130, 300, "join", len(ML)),
      "M": (70, 385, "Member", len(M)), "L": (190, 385, "Loan", len(L)), "B": (290, 300, "Book", len(B))},
     [("s", "p"), ("j2", "s"), ("j1", "j2"), ("B", "j2"), ("M", "j1"), ("L", "j1")])
sB, sM = sel(B, title="Emma"), sel(M, city="Turin")
LB = join(L, sB); R = join(sM, LB)
assert R == S
draw({"p": (570, 60, "π name", len(proj(R, "name"))), "j2": (570, 135, "join", len(R)),
      "sM": (480, 215, "σ city = Turin", len(sM)), "M": (480, 300, "Member", len(M)),
      "j1": (660, 215, "join", len(LB)), "L": (600, 300, "Loan", len(L)),
      "sB": (705, 300, "σ title = Emma", len(sB)), "B": (705, 385, "Book", len(B))},
     [("j2", "p"), ("sM", "j2"), ("M", "sM"), ("j1", "j2"), ("L", "j1"), ("sB", "j1"), ("B", "sB")])
d.text(200, 18, "as first written", size=15, bold=True); d.text(570, 18, "selections pushed down", size=15, bold=True)
d.text(20, 428, "red numbers: tuples passed upwards", size=12, color=RED, anchor="start")
d.save(__file__)

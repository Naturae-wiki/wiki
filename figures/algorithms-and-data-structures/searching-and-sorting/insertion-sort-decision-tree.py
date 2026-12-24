"""Decision tree of insertion sort on three distinct elements x, y, z, obtained by running the sort
on the six orders. Used by algorithms-and-data-structures/searching-and-sorting/lower-bound-for-comparison-sorting."""
import sys
from itertools import permutations
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, PALE


def run(values):
    """Insertion sort of names by value; return the questions with their answers and the result."""
    v = dict(zip("xyz", values))
    a, log = list("xyz"), []
    for i in range(1, 3):
        j = i
        while j > 0:
            ans = v[a[j]] < v[a[j - 1]]
            log.append((f"{a[j]} < {a[j - 1]} ?", ans))
            if not ans:
                break
            a[j - 1], a[j] = a[j], a[j - 1]
            j -= 1
    return log, " < ".join(a)


runs = [run(p) for p in permutations((1, 2, 3))]
special = tuple(ans for _, ans in run((5, 8, 2))[0])
d = Diagram(760, 362)
W, H, DY = 86, 46, 96


def draw(prefix, x, y, dx):
    here = [(log, out) for log, out in runs if tuple(a for _, a in log[:len(prefix)]) == prefix]
    hot = special[:len(prefix)] == prefix
    lw = 3 if hot else 1.5
    if len(here) == 1 and len(here[0][0]) == len(prefix):
        d.box(x - W / 2, y, W, 32, here[0][1], fill=PALE["green"], r=14, lw=lw, size=13)
        return
    q = here[0][0][len(prefix)][0]
    d.box(x - W / 2, y, W, H, f"{q}\n{len(here)} orders", fill="#ffffff", lw=lw, size=13)
    for ans, s, name in [(False, -1, "no"), (True, 1, "yes")]:
        X = x + s * dx
        child = prefix + (ans,)
        d.line([(x + s * 20, y + H), (X, y + DY)], lw=3 if special[:len(child)] == child else 1.5)
        mx, my = (x + s * 20 + X) / 2, y + (H + DY) / 2
        d.text(mx + s * 14, my - 6, name, size=13, anchor="start" if s > 0 else "end")
        draw(child, X, y + DY, dx / 2)


draw((), 380, 20, 190)
d.text(20, 43, "after 0 comparisons", anchor="start", size=12)
for i, s in enumerate(["1", "2", "3"], 1):
    d.text(20, 43 + DY * i, s, anchor="start", size=12)
d.save(__file__)

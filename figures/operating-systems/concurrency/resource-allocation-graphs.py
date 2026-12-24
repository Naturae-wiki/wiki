"""Two resource allocation graphs: three threads in a cycle with a fourth stuck behind them, and a cycle without deadlock
because one resource has two units. The threads able to finish are computed. Page operating-systems/concurrency/deadlock."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED, BLUE, INK


def finishing(held, wants, units):
    """Threads that can finish, if each asks for one more unit of the resource in wants."""
    free = {r: units[r] - sum(h == r for hs in held.values() for h in hs) for r in units}
    done = []
    while True:
        new = [t for t in held if t not in done and (t not in wants or free[wants[t]] > 0)]
        if not new:
            return done
        done.append(new[0])
        for r in held[new[0]]:
            free[r] += 1


def draw(d, pos, held, wants, units):
    done = finishing(held, wants, units)
    print("can finish:", done)
    def link(a, b, **kw):
        (x0, y0), (x1, y1) = pos[a], pos[b]
        L = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        def rim(n):
            return 20 if n in held else 19 / max(abs(ux), abs(uy))
        ra, rb = rim(a) + 1, rim(b) + 2
        d.line([(x0 + ra * ux, y0 + ra * uy), (x1 - rb * ux, y1 - rb * uy)], arrow=True, lw=2, **kw)
    for t, rs in held.items():
        for r in rs:
            link(r, t, color=INK)
    for t, r in wants.items():
        link(t, r, color=RED, dash="6 4")
    for n, (x, y) in pos.items():
        if n in held:
            d.node(x, y, n, r=20, fill=PALE["green"] if n in done else PALE["red"])
        else:
            d.box(x - 19, y - 19, 38, 38, fill="#ffffff")
            d.text(x, y - (6 if units[n] > 1 else 0), n)
            if units[n] > 1:
                for k in range(units[n]):
                    d.node(x - 6 + 12 * k, y + 10, r=3, fill=INK)


d = Diagram(720, 340)
hexa = {n: (165 + 95 * math.cos(math.radians(a)), 145 + 95 * math.sin(math.radians(a)))
        for n, a in zip(("T1", "K", "T2", "L", "T3", "J"), range(-120, 240, 60))}
hexa["T4"] = (30, 145 + 95 * math.sin(math.radians(60)))
draw(d, hexa,
     {"T1": ["J"], "T2": ["K"], "T3": ["L"], "T4": []}, {"T1": "K", "T2": "L", "T3": "J", "T4": "J"}
     , {"J": 1, "K": 1, "L": 1})
draw(d, {"T1": (440, 63), "S": (560, 63), "T2": (560, 180), "R": (440, 180), "T3": (675, 63)},
     {"T1": ["R"], "T2": ["S"], "T3": ["S"]}, {"T1": "S", "T2": "R"}, {"R": 1, "S": 2})
d.text(165, 283, "cycle, one unit each: deadlock", size=14, bold=True)
d.text(555, 283, "cycle, but T3 can finish: no deadlock", size=14, bold=True)
for x, dash, c, s in ((130, None, INK, "resource held by thread"), (400, "6 4", RED, "thread waits for resource")):
    d.line([(x, 318), (x + 44, 318)], color=c, lw=2, dash=dash, arrow=True)
    d.text(x + 54, 318, s, size=13, anchor="start")
d.save(__file__)

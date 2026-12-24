"""Two virtual machines whose guest page tables use the same guest frames, the second mapping made by the
hypervisor, and the composed (shadow) mapping, computed from the tables of the example. Used by
operating-systems/memory-and-storage/virtual-machines-and-containers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, BLUE, PALE

guest = {1: {5: 2, 6: 7}, 2: {5: 2, 6: 3}}
hyper = {1: {2: 9, 7: 4}, 2: {2: 1, 3: 6}}
shadow = {v: {p: hyper[v][f] for p, f in guest[v].items()} for v in guest}
assert shadow == {1: {5: 9, 6: 4}, 2: {5: 1, 6: 6}}

d = Diagram(720, 340)
d.text(105, 22, "virtual pages", bold=True)
d.text(340, 22, "guest frames", bold=True)
d.text(585, 22, "real frames", bold=True)
FY = lambda f: 44 + (f - 1) * 31
owner = {f: v for v in hyper for f in hyper[v].values()}
for f in range(1, 10):
    v = owner.get(f)
    d.box(530, FY(f), 110, 27, f"frame {f}", size=13,
          fill="#ffffff" if v is None else PALE["blue" if v == 1 else "ochre"], bold=v is not None)
    if v:
        d.text(650, FY(f) + 13, f"VM {v}", size=13, anchor="start")
for v, y0, c, name in ((1, 60, BLUE, "blue"), (2, 205, RED, "ochre")):
    d.text(14, y0 + 38, f"VM {v}", bold=True, anchor="start")
    for i, (p, f) in enumerate(guest[v].items()):
        y = y0 + i * 48
        d.box(60, y, 90, 30, f"page {p}", size=13, fill=PALE[name])
        d.box(295, y, 90, 30, f"frame {f}", size=13, fill=PALE[name], dash="5 4")
        d.line([(150, y + 15), (295, y + 15)], color=c, arrow=True)
        d.line([(385, y + 15), (530, FY(hyper[v][f]) + 13)], color=c, arrow=True)
d.text(222, 170, "guest's page tables", size=13)
d.text(457, 332, "hypervisor's mapping", size=13)
d.save(__file__)

"""Who knows the loan file format in two designs of a library program.
Used by software-engineering/designing-software/modularity-and-abstraction."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, PALE

USERS = ["lend", "return", "search", "fines", "report"]
d = Diagram(760, 330)
for x0, design in ((20, "direct"), (400, "hidden")):
    knows = USERS if design == "direct" else ["storage"]
    d.text(x0 + 170, 18, "Format known everywhere" if design == "direct" else "Format hidden in one module", bold=True)
    fy = 235
    for i, u in enumerate(USERS):
        x = x0 + i * 69
        k = u in knows
        d.box(x, 45, 62, 40, u, fill=PALE["red"] if k else "#ffffff", lw=2.5 if k else 1.2)
        target = (x0 + 110 + i * 30, fy if design == "direct" else 140)
        d.line([(x + 31, 85), target], arrow=True)
    if design == "hidden":
        d.box(x0 + 90, 140, 160, 40, "storage", fill=PALE["red"], lw=2.5)
        d.line([(x0 + 170, 180), (x0 + 170, fy)], arrow=True)
    d.box(x0 + 90, fy, 160, 38, "loan file", fill=PALE["grey"], r=8)
    n = len(knows)
    d.text(x0 + 170, 300, f"new format: {n} module{'s' if n > 1 else ''} to revise", color=RED)
d.text(380, 322, "thick border = the module knows the file format", size=12)
d.save(__file__)

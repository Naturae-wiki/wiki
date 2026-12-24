"""Where the data travel in a pipe (two copies through a kernel buffer) and in shared memory
(one page frame mapped by both processes). Page operating-systems/processes-and-scheduling/interprocess-communication."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED, BLUE

d = Diagram(720, 330)
for x0, title in ((10, "Pipe"), (380, "Shared memory")):
    d.text(x0 + 165, 18, title, size=15, bold=True)
    for x, name in ((x0, "process P"), (x0 + 200, "process Q")):
        d.box(x, 40, 130, 100)
        d.text(x + 65, 57, name, size=13)
for x in (10, 210):
    d.box(x + 20, 85, 90, 34, "red green" if x == 10 else "red", fill=PALE["ochre"], size=13)
# pipe
d.box(10, 195, 330, 100, lw=2.5)
d.text(175, 280, "kernel", size=13)
d.box(120, 214, 110, 32, "green", fill=PALE["ochre"], size=13)
d.text(175, 258, "buffer", size=12)
d.line([(75, 119), (75, 230), (119, 230)], color=BLUE, lw=2, arrow=True)
d.line([(231, 230), (275, 230), (275, 120)], color=BLUE, lw=2, arrow=True)
d.text(84, 166, "write: copy", size=13, color=BLUE, anchor="start")
d.text(284, 166, "read: copy", size=13, color=BLUE, anchor="start")
# shared memory
for x in (380, 580):
    d.box(x + 20, 85, 90, 34, "same page", fill="none", dash="5 4", size=13)
d.box(380, 195, 330, 100, lw=2.5)
d.text(545, 280, "physical memory", size=13)
d.box(500, 212, 90, 36, "red green", fill=PALE["ochre"], size=13)
d.line([(445, 119), (525, 211)], color=RED, lw=2, dash="5 4", arrow=True)
d.line([(645, 119), (565, 211)], color=RED, lw=2, dash="5 4", arrow=True)
d.text(545, 162, "both addresses", size=13, color=RED)
d.text(545, 178, "lead here", size=13, color=RED)
d.save(__file__)

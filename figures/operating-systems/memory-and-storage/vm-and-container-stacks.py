"""Layers of software under the same three applications: processes on one kernel, containers on one kernel,
virtual machines with a kernel each. Used by
operating-systems/memory-and-storage/virtual-machines-and-containers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, PALE

d = Diagram(720, 330)
W, w = 210, 64


def column(x, title, containers=False, vm=False):
    d.text(x + W / 2, 20, title, bold=True)
    base = 270
    d.box(x, base, W, 34, "hardware", fill=PALE["grey"])
    top = base - 42
    if vm:
        d.box(x, top, W, 34, "hypervisor", fill=PALE["red"], bold=True)
    else:
        d.box(x, top, W, 34, "kernel", fill=PALE["blue"], bold=True)
    for i in range(3):
        xi = x + i * (w + 9)
        y = top - 12
        if vm:
            d.box(xi, y - 46, w, 40, "guest\nkernel", size=12, fill=PALE["blue"], bold=True)
            y -= 52
        if vm or containers:
            d.box(xi, y - 46, w, 40, "libraries,\nfiles", size=12, fill=PALE["green"])
            y -= 52
        d.box(xi, y - 36, w, 30, f"app {i + 1}", size=13)
        if vm or containers:
            d.box(xi - 3, y - 42, w + 6, top - 12 - (y - 42) - 2, stroke=RED if vm else INK, dash="5 4")


column(14, "three virtual machines", vm=True)
column(255, "three containers", containers=True)
# plain processes: apps above a shared set of libraries
x = 496
d.text(x + W / 2, 20, "three ordinary processes", bold=True)
d.box(x, 270, W, 34, "hardware", fill=PALE["grey"])
d.box(x, 228, W, 34, "kernel", fill=PALE["blue"], bold=True)
d.box(x, 180, W, 34, "shared libraries, files", size=13, fill=PALE["green"])
for i in range(3):
    d.box(x + i * (w + 9), 140, w, 30, f"app {i + 1}", size=13)
d.save(__file__)

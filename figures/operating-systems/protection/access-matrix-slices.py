"""An access matrix with one column read as an ACL and one row read as capabilities.
Used by operating-systems/protection/access-control."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

users, files = ["ada", "bo", "cy"], ["notes", "report", "payroll"]
M = {("ada", "notes"): "read, write", ("ada", "report"): "read", ("bo", "notes"): "read",
     ("bo", "report"): "read, write", ("cy", "report"): "read", ("cy", "payroll"): "read, write"}
d = Diagram(760, 330)
W, H, x0, y0 = 105, 44, 60, 60
for j, f in enumerate(files):
    d.text(x0 + (j + .5) * W, y0 - 18, f, bold=True)
for i, u in enumerate(users):
    d.text(x0 - 26, y0 + (i + .5) * H, u, bold=True)
    for j, f in enumerate(files):
        d.box(x0 + j * W, y0 + i * H, W, H, M.get((u, f), "–"), size=13)
d.box(x0 + W, y0 - 3, W, 3 * H + 6, stroke=RED, lw=3, dash="7 4")
d.box(x0 - 3, y0, 3 * W + 6, H, stroke=BLUE, lw=3)
acl = [f"{u}: {M[u, 'report']}" for u in users if (u, "report") in M]
caps = [f"{f}: {M['ada', f]}" for f in files if ("ada", f) in M]
d.text(470, 26, "Row: capabilities of ada (solid)", anchor="start", bold=True)
d.box(470, 42, 210, 24 * len(caps) + 10, "\n".join(caps), fill=PALE["blue"])
d.line([(x0 + 3 * W + 3, y0 + H / 2), (468, y0 + H / 2)], color=BLUE, arrow=True)
d.text(470, 212, "Column: ACL of report (dashed)", anchor="start", bold=True)
d.box(470, 228, 210, 24 * len(acl) + 10, "\n".join(acl), fill=PALE["red"])
d.line([(x0 + 1.5 * W, y0 + 3 * H + 3), (x0 + 1.5 * W, 268), (468, 268)], color=RED, arrow=True, dash="7 4")
d.save(__file__)

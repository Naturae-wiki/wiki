"""Data flow diagram of the clinic calendar with two trust boundaries.
Used by content/cryptography/system-security/threat-modelling-and-secure-design.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

d = Diagram(720, 330)
d.box(20, 70, 110, 56, "Browser\n(patient)")
d.box(270, 70, 130, 56, "Web server", fill=PALE["blue"], r=14)
d.box(270, 220, 130, 56, "Reminder\nservice", fill=PALE["blue"], r=14)
d.box(590, 140, 110, 66, "Appointments\ndatabase", fill=PALE["ochre"])
d.line([(130, 88), (268, 88)], arrow=True)
d.line([(270, 110), (132, 110)], arrow=True)
d.text(200, 72, "request", size=13)
d.text(200, 127, "reply", size=13)
d.line([(400, 98), (588, 158)], arrow=True)
d.line([(400, 248), (588, 188)], arrow=True)
d.text(410, 82, "read and write rows", size=13, anchor="start")
d.text(410, 264, "read 2 columns only", size=13, anchor="start")
for x, n in ((165, 1), (555, 2)):
    d.line([(x, 40), (x, 300)], color=RED, lw=2, dash="7 5")
    d.text(x, 24, f"trust boundary {n}", size=13, color=RED)
d.save(__file__)

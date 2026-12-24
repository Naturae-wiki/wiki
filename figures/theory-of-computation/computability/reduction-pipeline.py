"""The reduction from HALT used in the proof of Rice's theorem: how a supposed decider for a
property B would become a decider for HALT, and what the constructed machine does in the two
cases. Used by theory-of-computation/computability/reductions-and-undecidability."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, RED, PALE

d = Diagram(760, 400)
d.text(20, 18, "(a) A decider for B would give a decider for HALT", bold=True, size=15, anchor="start")
d.box(120, 40, 500, 120, dash="6 4", r=8)
d.text(134, 56, "would decide HALT", size=13, anchor="start", color=GREY)
d.box(170, 78, 150, 60, "translator f\n(always stops)", fill=PALE["blue"])
d.box(440, 78, 150, 60, "supposed\ndecider for B", fill=PALE["red"])
d.line([(76, 108), (170, 108)], arrow=True)
d.text(44, 108, "(M, w)")
d.line([(320, 108), (440, 108)], arrow=True)
d.text(380, 94, "text of N")
d.line([(590, 108), (668, 108)], arrow=True)
d.text(704, 108, "yes / no")

d.text(20, 192, "(b) The machine N written by f, started on an input x", bold=True, size=15, anchor="start")
for k, (case, first, ok, out) in enumerate((("M halts on w", "run M on w:\nit stops", True, "N accepts the same\nwords as T: in B"),
                                            ("M does not halt on w", "run M on w:\nit never stops", False, "N accepts nothing:\nnot in B"))):
    y = 214 + 92 * k
    d.text(20, y + 32, case, anchor="start", bold=True)
    d.box(190, y, 140, 62, first, fill=PALE["ochre"])
    d.box(390, y, 130, 62, "run T on x" if ok else "run T on x\n(never reached)", fill=PALE["green"] if ok else "#ffffff",
          dash=None if ok else "5 4", color=INK if ok else GREY, stroke=INK if ok else GREY)
    d.line([(330, y + 31), (390, y + 31)], arrow=ok, dash=None if ok else "5 4", color=INK if ok else GREY)
    d.line([(520, y + 31), (580, y + 31)], arrow=ok, dash=None if ok else "5 4", color=INK if ok else GREY)
    d.text(588, y + 22, out.split("\n")[0], anchor="start")
    d.text(588, y + 41, out.split("\n")[1], anchor="start")
d.save(__file__)

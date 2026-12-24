"""Known inclusions among P, RP, BPP, BQP, NP and PSPACE, each line going up to the larger class.
Used by theory-of-computation/computational-complexity/randomised-and-quantum-complexity-classes."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, PALE

d = Diagram(680, 370)
at = {"PSPACE": (320, 40, "polynomial memory"), "NP": (180, 160, "short certificates"), "BQP": (460, 110, "qubits, error at most 1/3"),
      "BPP": (460, 200, "coins, error at most 1/3"), "RP": (320, 260, "coins, one-sided error"), "P": (320, 335, "no coins")}
for a, b in [("P", "RP"), ("RP", "BPP"), ("RP", "NP"), ("BPP", "BQP"), ("BQP", "PSPACE"), ("NP", "PSPACE")]:
    d.line([at[a][:2], at[b][:2]])
for k, (x, y, s) in at.items():
    d.box(x - 38, y - 16, 76, 32, k, fill=PALE["blue"], r=6, bold=True)
    left = k == "NP"
    d.text(x - 48 if left else x + 48, y, s, size=13, color=GREY, anchor="end" if left else "start")
d.save(__file__)

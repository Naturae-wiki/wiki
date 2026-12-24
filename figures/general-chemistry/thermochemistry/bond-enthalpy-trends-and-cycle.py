"""Left: average bond enthalpy against bond length for C-C and C-O bonds of order 1, 2 and 3.
Right: hydrogenation of ethyne through free gaseous atoms, computed from average bond enthalpies.
Used in general-chemistry/thermochemistry/bond-enthalpies.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, RED, BLUE, GREEN

CC = [(154, 345, "C–C"), (134, 611, "C=C"), (120, 837, "C≡C")]    # pm, kJ/mol, label
CO = [(143, 350, "C–O"), (123, 741, "C=O"), (113, 1080, "C≡O")]
HH, CH = 436, 415
BROKEN = CC[2][1] + 2 * CH + 2 * HH          # all bonds of C2H2 + 2 H2
FORMED = CC[0][1] + 6 * CH                   # all bonds of C2H6

fig = Svg(660, 380, 14)
X = lambda r: 70 + (r - 105) * 4.4
Y = lambda d: 330 - d * 0.235
fig.line(70, 330, 312, 330)
fig.line(70, 330, 70, 48)
for r in (110, 120, 130, 140, 150):
    fig.line(X(r), 330, X(r), 335)
    fig.text(X(r), 350, str(r), 13)
for d in range(0, 1201, 200):
    fig.line(65, Y(d), 70, Y(d))
    fig.text(61, Y(d) + 5, str(d), 13, anchor="end")
fig.text(190, 371, "bond length (pm)", 13)
fig.text(22, 28, "average bond enthalpy (kJ/mol)", 13, anchor="start")
fig.path([(X(r), Y(d)) for r, d, _ in CC], BLUE, 1.8)
fig.path([(X(r), Y(d)) for r, d, _ in CO], RED, 1.8, "6 4")
for r, d, label in CC:
    fig.circle(X(r), Y(d), 5, BLUE, BLUE)
    fig.text(X(r) + 10, Y(d) - 6, label, 15, BLUE, "start")
for r, d, label in CO:
    fig.rect(X(r) - 5, Y(d) - 5, 10, 10, RED, RED)
    if label == "C≡O":
        fig.text(X(r) + 11, Y(d) + 2, label, 15, RED, "start")
    else:
        fig.text(X(r) - 10, Y(d) + 17, label, 15, RED, "end")

fig.line(332, 20, 332, 370, width=1, dash="4 4")
Z = lambda h: 75 - 0.085 * h
fig.text(495, 28, "2 C(g) + 6 H(g)", 15, weight="bold")
fig.text(495, 48, "free atoms", 13)
fig.line(350, Z(0), 645, Z(0), width=2.4)
fig.line(350, Z(-BROKEN), 480, Z(-BROKEN), width=2.4)
fig.text(350, Z(-BROKEN) + 20, "C_2H_2 + 2 H_2", anchor="start")
fig.line(350, Z(-BROKEN), 645, Z(-BROKEN), width=1, dash="3 3")
fig.line(510, Z(-FORMED), 645, Z(-FORMED), width=2.4)
fig.text(577, Z(-FORMED) + 20, "C_2H_6")
fig.arrow(400, Z(-BROKEN) - 3, 400, Z(0) + 3, BLUE)
fig.text(408, 165, "break all bonds", 13, BLUE, "start")
fig.text(408, 185, f"+{BROKEN}", 14, BLUE, "start")
fig.arrow(530, Z(0) + 3, 530, Z(-FORMED) - 3, RED)
fig.text(538, 165, "form all bonds", 13, RED, "start")
fig.text(538, 185, f"−{FORMED}", 14, RED, "start")
fig.arrow(590, Z(-BROKEN) + 1, 590, Z(-FORMED) - 3, GREEN, width=2)
fig.text(598, Z(-(BROKEN + FORMED) / 2) + 5, f"−{FORMED - BROKEN}", 14, GREEN, "start")
fig.text(495, 362, "net reaction, in kJ/mol", 13, GREEN)
fig.save(__file__)

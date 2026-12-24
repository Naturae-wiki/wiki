"""Where the characters of living birds appear on a tree of archosaurs (branch lengths carry no time).

Used by evolutionary-biology/history-of-life/dinosaurs-and-the-origin-of-birds.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

TIPS = ["Crocodilians", "Pterosaurs", "Triceratops", "Apatosaurus", "Tyrannosaurus",
        "Velociraptor", "Archaeopteryx", "Enantiornithes", "Pigeon"]
GROUPS = {"Crocodilians", "Pterosaurs", "Enantiornithes", "Pigeon"}
# index of the first tip inside the clade -> character on the branch leading to it
MARKS = {2: "open hip socket", 4: "wishbone", 5: "vaned feathers, swivelling wrist",
         6: "long feathered wing", 7: "short tail with pygostyle", 8: "toothless beak"}
fig = Svg(660, 450)
last = len(TIPS) - 1
X = [40 + 50 * i for i in range(last)]           # node i splits tip i from all later tips
YT = [40 + 34 * i for i in range(last + 1)]
YN = [0.0] * (last + 1)
YN[last] = YT[last]
for i in range(last - 1, -1, -1):
    YN[i] = (YT[i] + YN[i + 1]) / 2
for i in range(last):
    end = X[i + 1] if i + 1 < last else 460
    fig.line(X[i], YT[i], 460, YT[i], width=2)
    fig.line(X[i], YT[i], X[i], YN[i + 1], width=2)
    fig.line(X[i], YN[i + 1], end, YN[i + 1], width=2)
for k, (i, label) in enumerate(MARKS.items(), 1):
    x = X[i - 1] + 25
    fig.line(x, YN[i] - 8, x, YN[i] + 8, RED, 5)
    fig.text(x, YN[i] + 24, str(k), 14, RED, weight="bold")
    col, row = divmod(k - 1, 3)
    fig.text(40 + 320 * col, 384 + 22 * row, f"{k}  {label}", 14, RED, "start")
for t, y in zip(TIPS, YT):
    fig.text(470, y + 5, t, 14, anchor="start", italic=t not in GROUPS)
fig.line(605, YT[2] - 8, 605, YT[last] + 8, BLUE, 2.5)
fig.text(612, (YT[2] + YT[last]) / 2 - 12, "dino-", 13, BLUE, "start")
fig.text(612, (YT[2] + YT[last]) / 2 + 4, "saurs", 13, BLUE, "start")
fig.save(__file__)

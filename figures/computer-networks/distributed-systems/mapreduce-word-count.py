"""Word count on three short documents with two reduce tasks: map output, shuffle by partition, and reduce
output, computed here. Used by computer-networks/distributed-systems/mapreduce."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

docs = ["rain falls on rain", "snow falls on hills", "rain on snow"]
parts = [{}, {}]
d = Diagram(720, 390)
for x, s in ((80, "input"), (270, "map output"), (500, "sorted groups"), (662, "output")):
    d.text(x, 18, s, bold=True)
RY = [140, 292]
for m, doc in enumerate(docs):
    y = 40 + m * 118
    d.box(10, y + 26, 140, 44, doc.replace(" ", " ", 1), size=13, fill=PALE["grey"])
    d.line([(150, y + 48), (190, y + 48)], arrow=True)
    for r in (0, 1):
        words = [w for w in doc.split() if len(w) % 2 == r]
        for w in words:
            parts[r].setdefault(w, []).append(1)
        by = y + r * 50
        d.box(190, by, 160, 44, "\n".join([" ".join(f"{w} 1," for w in words[k:k + 2]).rstrip(",") if k + 2 >= len(words)
              else " ".join(f"{w} 1," for w in words[k:k + 2]) for k in range(0, len(words), 2)]) or "(empty)",
              size=13, fill=PALE["blue" if r == 0 else "ochre"], dash=None if r == 0 else "5 4")
        d.line([(350, by + 22), (430, RY[r] + (m - 1) * 14)], color=BLUE if r == 0 else RED, arrow=True,
               dash=None if r == 0 else "5 4")
for r, p in enumerate(parts):
    h = 22 * len(p) + 16
    y = RY[r] - h / 2
    d.box(430, y, 140, h, "\n".join(f"{w}: {', '.join(map(str, v))}" for w, v in sorted(p.items())), size=14,
          fill=PALE["blue" if r == 0 else "ochre"], dash=None if r == 0 else "5 4")
    d.text(500, y - 14, "reduce task " + str(r), size=13)
    d.line([(570, RY[r]), (612, RY[r])], arrow=True)
    d.box(612, y, 100, h, "\n".join(f"{w} {sum(v)}" for w, v in sorted(p.items())), size=14, bold=True)
d.save(__file__)

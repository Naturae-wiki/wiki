"""The usual sequence of steps that turns river or lake water into drinking water, with the chemistry
of each step under its box and the optional softening step marked by a dashed outline.
Used by environmental-chemistry/water-and-carbon/water-hardness-and-treatment."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

d = Diagram(900, 300)
steps = [("intake and\nscreening", "removes\nlarge debris", PALE["grey"], None),
         ("coagulation and\nflocculation", "Al salts\nneutralise colloids", PALE["ochre"], None),
         ("settling", "flocs sink\nas sludge", PALE["ochre"], None),
         ("filtration", "sand removes\nfine particles", PALE["blue"], None),
         ("softening\n(optional)", "lime or ion\nexchange", PALE["green"], "6 4"),
         ("disinfection", "chlorine\n(hypochlorous acid)", PALE["red"], None)]
w, h, gap, y0 = 126, 64, 24, 70
for i, (name, note, fill, dash) in enumerate(steps):
    x = 20 + i * (w + gap)
    d.box(x, y0, w, h, name, fill=fill, r=6, size=13, dash=dash)
    d.box(x, y0 + h + 30, w, 50, note, size=12, stroke="none", color=INK)
    if i:
        d.line([(x - gap + 2, y0 + h / 2), (x - 2, y0 + h / 2)], arrow=True)
d.text(20, 30, "raw water from river, lake or well", size=13, anchor="start")
d.text(880, 30, "to the distribution network", size=13, anchor="end")
d.line([(40, 44), (40, y0 - 4)], arrow=True, color=GREY)
d.line([(860, y0 - 4), (860, 44)], arrow=True, color=GREY)
d.text(450, 270, "each step deals with a different target: debris, colloids, fine particles, dissolved ions, microbes", size=12, color=GREY)
d.save(__file__)

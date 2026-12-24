"""Log-odds of spam built up feature by feature for two messages, from the smoothed counts of the page
machine-learning/classical-models/naive-bayes-classifier."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

spam, ham = {"free": 3, "meeting": 0, "link": 2}, {"free": 1, "meeting": 3, "link": 2}
nS, nH = 4, 6


def term(f, present):
    s, h = (spam[f] + 1) / (nS + 2), (ham[f] + 1) / (nH + 2)
    return math.log(s / h) if present else math.log((1 - s) / (1 - h))


d = Diagram(720, 370)
for k, (title, meet) in enumerate((("(a) free, link", False), ("(b) free, link, meeting", True))):
    x0, unit = 190 + 370 * k, 62
    zero, left = x0, 390 if k else 20
    d.text(390 if k else 20, 20, title, size=14, anchor="start", bold=True)
    d.line([(zero, 45), (zero, 300)], INK, 1.2)
    for v in (-1, 0, 1):
        d.line([(zero + v * unit, 300), (zero + v * unit, 305)])
        d.text(zero + v * unit, 316, str(v).replace("-", "−"), size=12)
    d.line([(zero - 1.4 * unit, 300), (zero + 1.55 * unit, 300)])
    rows = [("prior", math.log(nS / nH)), ("free: yes", term("free", True)), ("link: yes", term("link", True)),
            ("meeting: " + ("yes" if meet else "no"), term("meeting", meet))]
    c, y = 0.0, 58
    for name, v in rows:
        d.box(zero + min(c, c + v) * unit, y, abs(v) * unit, 24, fill=PALE["red" if v > 0 else "blue"])
        d.text(left, y + 12, name, size=13, anchor="start")
        d.text(zero + max(c, c + v) * unit + 6, y + 12, f"{v:+.2f}".replace("-", "−"), size=13, anchor="start")
        d.line([(zero + (c + v) * unit, y + 24), (zero + (c + v) * unit, y + 48)], GREY, 1, dash="3 2")
        c += v; y += 48
    d.box(zero + min(0, c) * unit, y, abs(c) * unit, 24, fill=RED if c > 0 else BLUE)
    d.text(zero + max(0, c) * unit + 6, y + 12, f"{c:+.2f}".replace("-", "−"), size=13, anchor="start", bold=True)
    d.text(left, y + 12, "total", size=13, anchor="start", bold=True)
    d.text(zero - 20, 340, f"log-odds of spam; P(spam) = {1 / (1 + math.exp(-c)):.2f}", size=13)
d.save(__file__)

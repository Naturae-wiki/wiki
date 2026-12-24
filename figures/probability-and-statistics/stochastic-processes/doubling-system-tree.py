"""Tree of the doubling system with bankroll 7 on a fair coin, probabilities and means computed.
Used by probability-and-statistics/stochastic-processes/martingales."""
import sys
from fractions import Fraction as Fr
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREEN, PALE

d = Diagram(700, 360)
xs, y0, y1 = [70, 240, 410, 580], 230, 90
net, prob, stake = 0, Fr(1), 1
d.node(xs[0], y0, "0", r=22)
done, means = [], []
for r in range(3):
    a, b = xs[r], xs[r + 1]
    win, lose = net + stake, net - stake
    prob /= 2
    d.edge((a, y0), (b, y1), r=22, arrow=True, color=GREEN)
    d.edge((a, y0), (b, y0), r=22, arrow=True, color=RED, dash="6 4")
    d.text((a + b) / 2, y0 + 16, "lose", size=13, color=RED)
    d.text((a + b) / 2 - 34, (y0 + y1) / 2 - 8, "win", size=13, color=GREEN)
    d.text(a, y0 + 40, f"stake {stake}", size=13)
    d.node(b, y1, f"+{win}", r=22, fill=PALE["green"], stroke=GREEN)
    d.text(b, y1 - 36, f"stop, prob. {prob}", size=13)
    d.node(b, y0, f"−{-lose}", r=22, fill=PALE["red"] if r == 2 else "#ffffff")
    done.append((prob, win))
    means.append(sum(p * w for p, w in done) + prob * lose)
    net, stake = lose, stake * 2
d.text(xs[3], y0 + 40, f"stop, prob. {prob}", size=13)
d.text(20, 310, "mean net gain after the round", size=13, anchor="start")
for x, m in zip(xs[1:], means):
    d.text(x, 335, m, bold=True)
d.text(xs[0], 335, 0, bold=True)
d.save(__file__)

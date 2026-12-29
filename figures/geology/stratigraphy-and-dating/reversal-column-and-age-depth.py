"""Illustrative reversal column matched to the polarity time scale (GTS 2020 ages)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

rev = [0.773, 1.008, 1.076, 1.189, 1.221, 1.775, 1.934, 2.120, 2.155, 2.610, 3.032, 3.116, 3.207, 3.330, 3.596]
pol = lambda a: sum(a > r for r in rev) % 2 == 0          # True = normal
age = lambda h: 3.45 - h / 40 if h <= 67 else 1.775 - (h - 67) / 25   # invented deposition history
sites = np.arange(0, 95, 2.0)
P = [pol(age(h)) for h in sites]
b = [sites[i] - 1 for i in range(1, len(sites)) if P[i] != P[i - 1]]
fig, (a, c) = plt.subplots(1, 2, figsize=(9, 5.4), gridspec_kw=dict(width_ratios=[1, 3.2]), sharey=True)
edges = [0] + b + [95]
for i in range(len(edges) - 1):
    n = P[0] if i % 2 == 0 else not P[0]
    a.fill([0, 1, 1, 0], [edges[i]] * 2 + [edges[i + 1]] * 2, fc=INK if n else "white", ec=INK, lw=0.8)
a.plot([0, 1.08], [45, 45], color=RED, lw=2.2)
a.text(1.12, 45, "ash", color=RED, va="center")
a.set_xlim(0, 1.7); a.set_xticks([]); a.set_ylabel("height in section (m)")
a.set_title("Section", loc="left")
a.spines["left"].set_bounds(0, 95)
for s in ("top", "right", "bottom"): a.spines[s].set_visible(False)
# time scale along the bottom
e = [0] + rev[:-1] + [3.596]
for i in range(len(e) - 1):
    c.fill([e[i], e[i + 1], e[i + 1], e[i]], [-13, -13, -5, -5], fc=INK if i % 2 == 0 else "white", ec=INK, lw=0.7)
m = {5: 3.330, 9: 3.207, 13: 3.116, 17: 3.032, 33: 2.610, 51: 2.155, 53: 2.120, 61: 1.934, 67: 1.775, 85: 1.076, 87: 1.008, 93: 0.773}
assert list(m) == [int(k) for k in b]
for h, t in m.items():
    c.plot([t, t], [-5, h], color=INK, lw=0.5, alpha=0.5)
c.plot(list(m.values()), list(m), "o-", color=BLUE, ms=6, lw=1.6)
c.errorbar([2.32], [45], xerr=[0.05], fmt="s", color=RED, ms=8, capsize=4, lw=2)
c.text(2.42, 45, "ash, 2.32 Ma", color=RED, va="center", ha="right")
c.text(2.55, 16, "40 m per\nmillion years", color=BLUE, ha="left")
c.text(1.60, 86, "26 m per\nmillion years", color=BLUE, ha="right", va="center")
c.set_xlim(3.6, 0); c.set_ylim(-14, 97)
c.set_xticks([3, 2, 1, 0]); c.set_xlabel("age (Ma)")
a.set_yticks([0, 25, 50, 75])
for s in ("top", "right"): c.spines[s].set_visible(False)
c.set_title("Match to the time scale", loc="left")
fig.tight_layout()
save(fig)

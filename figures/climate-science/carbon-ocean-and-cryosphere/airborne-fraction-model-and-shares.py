import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

k = 0.02
t = np.linspace(0, 50, 60)
fig, (p, q) = plt.subplots(1, 2, figsize=(8.2, 3.6))
for r, col, lab in ((0.02, RED, "+2% a year"), (0.0, INK, "constant"), (-0.02, BLUE, r"$-$2% a year")):
    s = r + k
    A = 0.5 + r * t if s == 0 else r / s + (0.5 - r / s) * np.exp(-s * t)
    p.plot(t, A, color=col)
    p.text(51, A[-1], lab, color=col, va="center", fontsize=9)
p.axhline(0, color="0.6", lw=0.8)
p.set_xlim(0, 72)
p.set_xticks(range(0, 51, 10))
p.set_xlabel("years")
p.set_ylabel("airborne fraction $A$")
p.set_title("(a)", loc="left")
for i, (E, v) in enumerate(((11.2, (5.6, 3.2, 2.4)), (11.6, (7.9, 3.4, 1.9)))):
    base = 0
    for x, lab, col in zip(np.array(v) / E * 100, ("air", "ocean", "land"), (RED, BLUE, GREEN)):
        q.bar(i, x, 0.7, bottom=base, color=col, edgecolor="white")
        q.text(i, base + x / 2, f"{lab} {x:.0f}", color="white", ha="center", va="center", fontsize=9)
        base += x
q.axhline(100, color=INK, lw=1, ls="--")
q.set_xticks([0, 1], ["2015-2024", "2024"])
q.set_ylabel("% of emissions")
q.set_title("(b)", loc="left")
fig.tight_layout()
save(fig)

import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Load: 4.6 kW at 230 V, 50 Hz, power factor 0.70 lagging, corrected to 0.95
P = 4.6
Q1 = P * np.tan(np.arccos(0.70))
Q2 = P * np.tan(np.arccos(0.95))

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.3), gridspec_kw=dict(width_ratios=[1.15, 1]))

arrow(a, (0, 0), (P, 0), INK)
arrow(a, (0, 0), (P, Q1), RED)
arrow(a, (0, 0), (P, Q2), BLUE, ls="--")
arrow(a, (P, 0), (0, Q1), INK, lw=1.5)
arrow(a, (P + 0.3, Q1), (0, Q2 - Q1), BLUE)
a.plot([P, P + 0.42], [Q2, Q2], color=INK, lw=0.8)
a.text(P / 2, -0.3, "$P$ = 4.60 kW", ha="center", va="center")
a.text(P + 0.5, (Q1 + Q2) / 2, "capacitor\n$Q_C$ = 3.18 kvar", color=BLUE, va="center")
a.text(P + 0.5, Q2 / 2, "$Q_2$ = 1.51 kvar", va="center")
a.text(P, Q1 + 0.25, "$Q_1$ = 4.69 kvar", ha="center", va="center")
a.text(1.9, 2.4, "$S_1$ = 6.57 kVA", color=RED, ha="right", va="center")
a.text(2.45, 1.18, "$S_2$ = 4.84 kVA", color=BLUE, ha="center", va="center", rotation=np.degrees(np.arctan(Q2 / P)))
a.set_xlim(-0.4, 7.4)
a.set_ylim(-0.6, 5.2)
bare(a)

pf = np.cos(np.linspace(np.arccos(0.70), 0, 36))
b.plot(pf, Q1 - P * np.tan(np.arccos(pf)), color=BLUE, lw=2)
b.plot(pf, 100 * (0.70 / pf) ** 2 / 20, color=RED, lw=2, ls="--")
b.plot([0.95], [Q1 - Q2], "o", color=BLUE)
b.plot([0.95], [100 * (0.70 / 0.95) ** 2 / 20], "s", color=RED)
b.text(0.845, 1.15, "capacitor (kvar)", color=BLUE)
b.text(0.755, 4.55, "supply loss (%)", color=RED)
b.set(xlabel="power factor after correction", ylabel="$Q_C$ (kvar)", xlim=(0.7, 1.003), ylim=(0, 5.2))
c = b.twinx()
c.set_ylim(0, 104)
c.set_ylabel("loss (% of original)")
c.spines["right"].set_visible(True)
b.set_xticks([0.7, 0.8, 0.9, 1.0])
fig.tight_layout()
save(fig)

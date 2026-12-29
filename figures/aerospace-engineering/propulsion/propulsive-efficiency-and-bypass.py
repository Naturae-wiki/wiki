import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: ideal propulsive efficiency. Right: thrust for a fixed core power, 50 kg/s core, V = 250 m/s.
V, mc, P = 250.0, 50.0, 0.5 * 50 * (900.0**2 - 250.0**2)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(8, 4))
r = np.linspace(1, 5, 30)
ax.plot(r, 2 / (1 + r), color=INK)
for b, mk in ((0, "s"), (5, "^"), (10, "o")):
    x = np.sqrt(V * V + 2 * P / (mc * (1 + b))) / V
    ax.plot([x], [2 / (1 + x)], mk, color=RED, ms=7)
    ax.text(x + 0.12, 2 / (1 + x) + 0.025, f"$B={b}$")
ax.set_xlabel("jet speed / flight speed, $v_e/V$")
ax.set_ylabel("propulsive efficiency")
ax.set_ylim(0, 1.05)
ax.set_xlim(0.9, 5)
ax.set_yticks([0, 0.5, 1])
bx.set_yticks([0, 20, 40, 60, 80])
b = np.linspace(0, 15, 30)
v = np.sqrt(V * V + 2 * P / (mc * (1 + b)))
bx.plot(b, mc * (1 + b) * (v - V) / 1e3, color=BLUE)
bx.axhline(P / V / 1e3, color=INK, ls="--", lw=1)
bx.text(15, P / V / 1e3 + 1.5, "limit $P/V$", ha="right")
bx.set_ylim(0, 85)
bx.set_xlim(0, 15.3)
bx.set_xticks([0, 5, 10, 15])
bx.set_xlabel("bypass ratio $B$")
bx.set_ylabel("thrust (kN)")
fig.tight_layout()
save(fig)

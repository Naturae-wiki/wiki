import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save




def is_topology(fam):
    return all(u | v in fam and u & v in fam for u in fam for v in fam)


X = frozenset("abc")
F = [
    (["a", "ab", "ac"], "topology", GREEN),
    (["a", "b"], r"$\{a\}\cup\{b\}$ missing", RED),
    (["ab", "bc"], r"$\{a,b\}\cap\{b,c\}$ missing", RED),
]
fig, axs = plt.subplots(1, 3, figsize=(7.6, 2.7))
# a, b, c at the corners of a triangle so that each pair can be circled
P = {"a": np.array([0.0, 0.9]), "b": np.array([-0.8, -0.4]), "c": np.array([0.8, -0.4])}
th = np.linspace(0, 2 * np.pi, 80)
for ax, (sets, text, col) in zip(axs, F):
    fam = {frozenset(), X} | {frozenset(s) for s in sets}
    assert is_topology(fam) == (text == "topology")
    ax.plot(1.55 * np.cos(th), 0.05 + 1.5 * np.sin(th), color=INK, lw=1.2)
    for s, c in zip(sets, [OCHRE, BLUE, RED] if sets[0] == "a" else [BLUE, OCHRE]):
        pts = [P[k] for k in s]
        m = sum(pts) / len(pts)
        if len(s) == 1:
            e = m + np.c_[0.25 * np.cos(th), 0.25 * np.sin(th)]
        else:
            d = pts[1] - pts[0]
            L = np.hypot(*d)
            u = d / L
            n = np.array([-u[1], u[0]])
            e = m + np.outer((L / 2 + 0.36) * np.cos(th), u) + np.outer(0.42 * np.sin(th), n)
        ax.fill(e[:, 0], e[:, 1], color=c, alpha=0.13, lw=0)
        ax.plot(e[:, 0], e[:, 1], color=c, lw=1.6)
    for k, p in P.items():
        ax.text(*p, f"${k}$", ha="center", va="center", fontsize=12)
    ax.text(0, -1.85, text, ha="center", va="center", color=col, fontsize=10)
    ax.set_xlim(-1.75, 1.75)
    ax.set_ylim(-2.1, 1.65)
    bare(ax)
save(fig)

import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: ISO tolerance zones for a 50 mm size (micrometres). Right: gap of a four-part stack.
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4), gridspec_kw=dict(width_ratios=[1.25, 1], wspace=0.3))
for x, lo, hi, n, col, h in [(0, 0, 25, "H7", BLUE, ""), (1, -50, -25, "f7", GREEN, "//"), (2, -16, 0, "h6", GREEN, "//"),
                             (3, 2, 18, "k6", OCHRE, "xx"), (4, 26, 42, "p6", RED, "..")]:
    a.fill([x-.32, x+.32, x+.32, x-.32], [lo, lo, hi, hi], fc=col, ec=INK, alpha=0.45, lw=1)
    a.text(x, hi+2, n, ha="center", weight="bold")
    a.text(x+.36, hi, f"{hi:+d}" if hi else "0", va="center", fontsize=8); a.text(x+.36, lo, f"{lo:+d}" if lo else "0", va="center", fontsize=8)
a.axhline(0, color=INK, lw=1); a.plot([-.4, 4.8], [25, 25], color=BLUE, lw=0.8, ls=":")
for x, s in [(0, "hole"), (1, "loose"), (2, "sliding"), (3, "either"), (4, "press")]:
    a.text(x, -61, s, ha="center", fontsize=9)
a.set_xlim(-.5, 4.85); a.set_ylim(-66, 54); a.set_xticks([]); a.set_yticks([-50, 0, 50])
a.set_ylabel("deviation (µm)")
m, s = 0.20, np.sqrt(.08**2+.04**2+.06**2+.04**2)/3
x = np.linspace(-.02, .42, 61); y = np.exp(-((x-m)/s)**2/2)
b.plot(x, y, color=INK); k = np.linspace(m-3*s, m+3*s, 22); b.fill_between(k, np.exp(-((k-m)/s)**2/2), color=BLUE, alpha=0.25)
for v in (-.02, .42): b.axvline(v, color=RED, ls="--", lw=1.2)
b.axvline(0, color=INK, lw=1)
b.annotate("", (m-3*s, 1.09), (m+3*s, 1.09), arrowprops=dict(arrowstyle="<->", color=BLUE)); b.text(m, 1.125, r"statistical $\pm0.115$", ha="center", color=BLUE)
b.annotate("", (-.02, 1.24), (.42, 1.24), arrowprops=dict(arrowstyle="<->", color=RED)); b.text(m, 1.26, r"worst case $\pm0.22$", ha="center", color=RED)
b.set_ylim(0, 1.36); b.set_xlim(-.06, .46); b.set_yticks([]); b.set_xticks([0, .2, .4]); b.set_xlabel("gap (mm)")
save(fig)

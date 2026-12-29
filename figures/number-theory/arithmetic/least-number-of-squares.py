import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

N = 100
least = [0] + [9]*N
for n in range(1, N+1):
    least[n] = 1 + min(least[n-k*k] for k in range(1, int(n**.5)+1))
col = {1: "#ffffff", 2: "#d5e0e7", 3: "#8fafc2", 4: BLUE}
fig, ax = plt.subplots(figsize=(5.4, 5.8))
for n in range(1, N+1):
    c, r = (n-1) % 10, (n-1)//10
    ax.add_patch(plt.Rectangle((c, -r), 1, -1, fc=col[least[n]], ec=INK, lw=.6))
    ax.text(c+.5, -r-.5, str(n), ha="center", va="center", fontsize=10, color="white" if least[n] == 4 else INK)
for k in range(1, 5):
    x = 1 + 2.2*(k-1)
    ax.add_patch(plt.Rectangle((x, -11), .6, .6, fc=col[k], ec=INK, lw=.6))
    ax.text(x+.8, -10.7, str(k), va="center")
ax.set_xlim(-.1, 10.1); ax.set_ylim(-11.2, .1)
bare(ax)
save(fig)

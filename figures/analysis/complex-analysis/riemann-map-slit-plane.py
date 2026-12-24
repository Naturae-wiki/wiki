import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(7.4, 3.7))
F = lambda w: ((1 + w)/(1 - w))**2
R = 6
def both(w, c):
    v = w[[0, -1]] if c == RED else w  # a radius needs two points
    a.plot(v.real, v.imag, color=c, lw=1.2)
    z = F(w)
    z = np.where((abs(z.real) < 3*R) & (abs(z.imag) < 3*R), z, np.nan)
    b.plot(z.real, z.imag, color=c, lw=1.2)
t = np.linspace(0, 2*np.pi, 193)
for r in (.2, .4, .6, .8):
    both(r*np.exp(1j*t), BLUE)
s = np.linspace(0, .985, 90)
for k in range(12):
    both(s*np.exp(1j*np.pi*k/6), RED)
a.plot(np.cos(t), np.sin(t), color=INK, lw=2)
b.plot([-R, 0], [0, 0], color=INK, lw=3)
a.plot(0, 0, "o", color=INK, ms=5); b.plot(1, 0, "o", color=INK, ms=5)
for ax, l in ((a, 1.1), (b, R)):
    ax.set_xlim(-l, l); ax.set_ylim(-l, l); ax.set_aspect("equal")
    ax.set_xticks([-1, 0, 1] if l < 2 else [-4, 0, 4]); ax.set_yticks([-1, 0, 1] if l < 2 else [-4, 0, 4])
save(fig)

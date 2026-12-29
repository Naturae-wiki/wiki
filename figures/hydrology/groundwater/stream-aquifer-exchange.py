import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

K, b, y = 0.5, 0.5, 1.0                  # m/d, m, m
zs, zb = 0.0, -(y + b)                   # stream level; bottom of the bed layer
h = np.array([-3.0, zb, zs, 1.0])
q = K * (np.maximum(h, zb) - zs) / b
print(q)
fig, ax = plt.subplots(figsize=(6, 3.8))
ax.axhline(0, color=INK, lw=0.8)
ax.axvline(0, color=INK, lw=0.8, ls=":")
ax.axvline(zb, color=INK, lw=0.8, ls=":")
ax.plot(h[2:], q[2:], color=BLUE, lw=2.5)
ax.plot(h[1:3], q[1:3], color=OCHRE, lw=2.5)
ax.plot(h[:2], q[:2], color=RED, lw=2.5)
ax.text(0.5, 0.95, "gaining", color=BLUE, ha="center")
ax.text(-0.98, -0.42, "losing,\nconnected", color=OCHRE, ha="center")
ax.text(-2.3, -1.4, "losing, disconnected", color=RED, ha="center")
ax.text(0.05, -1.75, "stream level", ha="left")
ax.text(zb + 0.05, -1.75, "bottom of bed", ha="left")
ax.set_xlim(-3, 1)
ax.set_ylim(-1.9, 1.2)
ax.set_xlabel("aquifer head relative to the stream level (m)")
ax.set_ylabel("flux into the stream (m/d)")
save(fig)

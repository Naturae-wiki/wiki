import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

z = np.linspace(0, 5, 21)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.6), gridspec_kw=dict(width_ratios=[1, 1.35]))
ax.plot(63 * np.exp(-0.51 * z), z, color=BLUE)
ax.plot(40 * np.exp(-0.27 * z), z, color=OCHRE, ls="--")
ax.axvline(26, color=INK, lw=1, ls=":")
ax.text(27, 4.95, "tightest packing\nof equal spheres", fontsize=10, va="bottom")
ax.text(47, 0.75, "mud", color=BLUE)
ax.text(27, 0.55, "sand", color=OCHRE)
ax.set_xlim(0, 70)
ax.set_ylim(5, 0)
ax.set_xticks([0, 20, 40, 60])
ax.set_yticks(range(6))
ax.set_xlabel("porosity (%)")
ax.set_ylabel("burial depth (km)")

# Three stages of a sand, as plane sketches; grain outlines are circles cut flat halfway to each neighbour
bx.set_xlim(-0.1, 10.1)
bx.set_ylim(-0.1, 3.7)
bare(bx)
fig.tight_layout()
fig.canvas.draw()
pt = (bx.transData.transform((1, 0)) - bx.transData.transform((0, 0)))[0] * 72 / fig.dpi   # points per unit
a = np.linspace(0, 2 * np.pi, 37)
for k, (title, sx, sy) in enumerate((
        ("loose", 1.0, 1.0),
        ("compacted", 0.94, 0.80),
        ("cemented", 0.94, 0.80))):
    x0, shift = k * 3.5, 0 if k == 0 else 0.5
    near = [(sx, 0), (-sx, 0)] + [(e * shift * sx, s * sy) for e in (-1, 1) for s in (-1, 1)]
    rad = np.full_like(a, 0.5)
    for nx, ny in near:
        c = np.cos(a - np.arctan2(ny, nx))
        rad = np.where(c > 0.05, np.minimum(rad, np.hypot(nx, ny) / 2 / np.maximum(c, 0.05)), rad)
    shape = np.c_[rad * np.cos(a), rad * np.sin(a)]
    box = plt.Rectangle((x0, 0), 3, 3, facecolor=OCHRE if k == 2 else "#c9dbe8", edgecolor="none", zorder=0)
    bx.add_patch(box)
    cx = [x0 + (i + (0.5 if k == 0 else 0.25 + 0.5 * (j % 2))) * sx for j in range(5) for i in range(-1, 4)]
    cy = [(j + 0.5) * sy for j in range(5) for i in range(-1, 4)]
    ln, = bx.plot(cx, cy, ls="", marker=shape, ms=2 * np.abs(shape).max() * pt, mfc="#f0e8d8", mec=INK, mew=0.9)
    ln.set_clip_path(box)
    bx.add_patch(plt.Rectangle((x0, 0), 3, 3, fill=False, edgecolor=INK, lw=1.5, zorder=5))
    bx.text(x0 + 1.5, 3.15, title, ha="center", va="bottom")
save(fig)

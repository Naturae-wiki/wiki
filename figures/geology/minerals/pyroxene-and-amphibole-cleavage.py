"""Cross-sections of a pyroxene and an amphibole perpendicular to the chains, same scale.
Cell: diopside a=0.975, b=0.890 nm, beta=105.6; tremolite a=0.986, b=1.805 nm, beta=104.8."""
import sys
from pathlib import Path as FilePath
sys.path.insert(0, str(next(p for p in FilePath(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, bare, save
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Arc

fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.2))
XM, YM = 2.0, 1.6
for ax, name, a, b, beta, wide in ((axes[0], "Pyroxene: single chains", 0.975, 0.890, 105.6, 0.50),
                                   (axes[1], "Amphibole: double chains", 0.986, 1.805, 104.8, 0.58)):
    A = a * np.sin(np.radians(beta))
    beams = []
    for i in range(-6, 7):
        for j in range(-6, 7):
            if (i + j) % 2:
                continue
            x, y = i * b / 2, j * A / 2
            w, h = wide * b / 2, 0.19 * A
            if abs(x) + w > XM or abs(y) + h > YM:
                continue
            n = 0.72 * w  # narrow waist: apices of the two chains face each other
            beams.append(Path([(x - w, y - h), (x + w, y - h), (x + n, y), (x + w, y + h), (x - w, y + h), (x - n, y), (x - w, y - h)],
                              [1, 2, 2, 2, 2, 2, 79]))
    ax.add_patch(PathPatch(Path.make_compound_path(*beams), fc="#a9c0d0", ec=INK, lw=0.8))
    s = A / b
    for sign in (1, -1):
        for c in np.arange(-9.5, 10) * A:
            xs = np.linspace(-XM, XM, 801)
            ys = sign * s * xs + c
            ok = np.abs(ys) <= YM
            if ok.sum() > 2:
                bold = abs(c + 0.5 * A) < 1e-6 if sign == 1 else abs(c + 0.5 * A) < 1e-6
                ax.plot(xs[ok][[0, -1]], ys[ok][[0, -1]], color=RED, lw=2.4 if bold else 0.9, ls="-" if bold else "--")
    # the bold lines cross at (0, -A/2)
    th = np.degrees(np.arctan(s))
    ax.add_patch(Arc((0, -A / 2), 0.62, 0.62, theta1=th, theta2=180 - th, color=INK, lw=1.4))
    ax.text(0, YM + 0.2, f"{name}, {180 - 2 * th:.0f}°", ha="center")
    ax.plot([-XM, -XM + 1], [-YM - 0.16] * 2, color=INK, lw=2)
    ax.text(-XM + 1.1, -YM - 0.16, "1 nm", va="center", fontsize=9)
    ax.set_xlim(-XM - 0.05, XM + 0.05); ax.set_ylim(-YM - 0.3, YM + 0.45)
    bare(ax)
    print(name, 180 - 2 * th)
fig.tight_layout()
save(fig)

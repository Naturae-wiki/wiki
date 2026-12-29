import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

L, D, A, m = 10.0, 1.0, 50.0, 9          # km, km, m, waves
def terms(x, z, B):                      # stream function / K, and flux components (arbitrary units)
    psi, qx, qz = 0, 0, 0
    for amp, k in ((A, np.pi / L), (B, m * np.pi / L)):
        c = np.cosh(k * D)
        psi = psi + amp * np.sin(k * x) * np.sinh(k * z) / c
        qx = qx + amp * k * np.sin(k * x) * np.cosh(k * z) / c
        qz = qz - amp * k * np.cos(k * x) * np.sinh(k * z) / c
    return psi, qx, qz
x, z = np.linspace(0, L, 201), np.linspace(0, D, 41)
X, Z = np.meshgrid(x, z)
fig, axs = plt.subplots(2, 1, figsize=(7, 5.2), sharex=True)
for ax, B in zip(axs, (0, 10)):
    psi = terms(X, Z, B)[0]
    ax.contour(X, Z, psi, levels=np.arange(1, 40, 5.5) if B else np.arange(2, 14, 3), colors=BLUE, linewidths=1.2, linestyles="-")
    if B:
        ax.contour(X, Z, psi, levels=[-2], colors=BLUE, linewidths=1.2, linestyles="-")
    wt = 1.08 + (A * np.cos(np.pi * x / L) + B * np.cos(m * np.pi * x / L) + 60) / 400
    ax.plot(x[::4], wt[::4], color=INK, lw=1.8)
    ax.axhline(D, color=INK, lw=0.6, ls=":")
    ax.axhline(0, color=INK, lw=2.5)
    q = terms(x, D, B)[2]
    s = np.sign(np.round(q, 9))
    s[s == 0] = 1
    ch = [0] + [i for i in range(1, len(x)) if s[i] * s[i - 1] < 0] + [len(x) - 1]
    for a, b in zip(ch, ch[1:]):
        ax.plot([x[a], x[b]], [1.03, 1.03], color=OCHRE if s[(a + b) // 2] < 0 else BLUE, lw=5, solid_capstyle="butt")
    pts = [(5, 0.3), (5, 0.7)] if not B else [(3, 0.2), (5, 0.12), (7, 0.2)]
    for p in pts:
        _, a, b = terms(p[0], p[1], B)
        u = np.array([a, b]) / np.hypot(a / 10, b)
        arrow(ax, p, u * 0.02, INK, 1.2)
    ax.set_ylim(-0.03, 1.42)
    ax.set_yticks([0, 0.5, 1])
    ax.set_ylabel("height (km)")
axs[1].set_xlabel("distance from the divide (km)")
axs[0].text(9.9, 1.27, "single slope", ha="right")
axs[1].text(9.9, 1.27, "slope with hills", ha="right")
axs[0].set_xlim(0, L)
save(fig)

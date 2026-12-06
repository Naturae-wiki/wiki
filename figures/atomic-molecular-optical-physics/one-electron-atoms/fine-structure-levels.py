"""Fine structure of the hydrogen levels n = 2 and n = 3, built up term by term.
Used by content/atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md.

Run: python figures/atomic-molecular-optical-physics/one-electron-atoms/fine-structure-levels.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

ALPHA = 7.2973525643e-3
MC2 = 510998.950  # electron rest energy, eV
UNIT = MC2 * ALPHA**4 * 1e6  # m c^2 alpha^4 in micro-eV
LETTERS = "spdf"
COLOURS = {0: RED, 1: BLUE, 2: GREEN}
STYLES = {0: "-", 1: "--", 2: "-."}


def e_rel(n, l):
    """Relativistic kinetic-energy correction, micro-eV."""
    en2 = UNIT / (4 * n**4)  # E_n^2 / (m c^2)
    return -0.5 * en2 * (4 * n / (l + 0.5) - 3)


def e_so_darwin(n, l, j):
    """Spin-orbit (l > 0) or Darwin (l = 0) correction, micro-eV."""
    en2 = UNIT / (4 * n**4)
    if l == 0:
        return 2 * n * en2
    x = j * (j + 1) - l * (l + 1) - 0.75
    return en2 * n * x / (l * (l + 0.5) * (l + 1))


def level(ax, x, y, l, w=0.55):
    ax.plot([x - w / 2, x + w / 2], [y, y], color=COLOURS[l], lw=2.4, ls=STYLES[l], solid_capstyle="butt")


def link(ax, x0, y0, x1, y1, w=0.55):
    ax.plot([x0 + w / 2, x1 - w / 2], [y0, y1], color=INK, lw=0.6, ls=":", alpha=0.7)


fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.6))
for ax, n in zip(axes, (2, 3)):
    finals = {}
    for l in range(n):
        level(ax, 0, 0, l, w=0.55)
        y1 = e_rel(n, l)
        level(ax, 1, y1, l)
        link(ax, 0, 0, 1, y1)
        for j in ([0.5] if l == 0 else [l - 0.5, l + 0.5]):
            y2 = y1 + e_so_darwin(n, l, j)
            level(ax, 2, y2, l)
            link(ax, 1, y1, 2, y2)
            finals.setdefault(round(y2, 6), []).append(f"${n}{LETTERS[l]}_{{{int(2 * j)}/2}}$")
        ax.text(1.32, y1, f"${n}{LETTERS[l]}$", va="center", fontsize=10, color=INK)
    for y2, names in finals.items():
        ax.text(2.32, y2, ", ".join(names), va="center", fontsize=10, color=INK)
    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels(["Bohr $E_n$", "+ relativistic\nkinetic energy", "+ spin–orbit\nand Darwin"], fontsize=9)
    ax.set_xlim(-0.45, 3.35)
    ax.axhline(0, color=INK, lw=0.4, alpha=0.3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.set_title(f"$n = {n}$", fontsize=12)
axes[0].set_ylabel(r"shift from $E_n$ ($\mu\mathrm{eV}$)")
fig.tight_layout()
save(fig)

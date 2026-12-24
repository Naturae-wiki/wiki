"""Combining devices to prove the equivalence of the two statements. Used by content/thermodynamics/second-law/equivalence-of-the-statements-of-the-second-law.md.

Run: python figures/thermodynamics/second-law/equivalence-proof.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

def box(ax, xy, w, h, text, fc):
    ax.add_patch(plt.Rectangle(xy, w, h, fc=fc, ec=INK))
    ax.text(xy[0] + w / 2, xy[1] + h / 2, text, ha="center", va="center")


def device(ax, x, label, top, bottom, side, up=False):
    """Hot reservoir above, cold below, device circle in the middle; arrows of heat and work."""
    ax.add_patch(plt.Circle((x, 0), 0.45, fc="white", ec=INK))
    ax.text(x, 0, label, ha="center", va="center")
    ax.annotate("", xy=(x, 1.1) if up else (x, 0.45), xytext=(x, 0.45) if up else (x, 1.1),
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.5))
    ax.annotate("", xy=(x, -1.1) if not up else (x, -0.45), xytext=(x, -0.45) if not up else (x, -1.1),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2.5))
    ax.text(x + 0.1, 0.75, top, color=RED)
    ax.text(x + 0.1, -0.8, bottom, color=BLUE)
    if side:
        ax.annotate("", xy=(x + 1.2, 0) if not up else (x + 0.45, 0), xytext=(x + 0.45, 0) if not up else (x + 1.2, 0),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=2.5))
        ax.text(x + 0.75, 0.12, side)


fig, axs = plt.subplots(1, 2, figsize=(7.5, 3.8))
ax = axs[0]
box(ax, (-1.2, 1.1), 3.6, 0.5, "$T_h$", "#f1d9d3")
box(ax, (-1.2, -1.6), 3.6, 0.5, "$T_c$", "#d6e2ec")
device(ax, -0.4, "C", "$Q_c$", "$Q_c$", "", up=True)
device(ax, 1.2, "E", "$Q_h$", "$Q_c$", "$W$")
ax.set_title("no Clausius → no Kelvin-Planck", fontsize=10)
ax = axs[1]
box(ax, (-1.2, 1.1), 3.6, 0.5, "$T_h$", "#f1d9d3")
box(ax, (-1.2, -1.6), 3.6, 0.5, "$T_c$", "#d6e2ec")
ax.add_patch(plt.Circle((-0.4, 0), 0.45, fc="white", ec=INK))
ax.text(-0.4, 0, "K", ha="center", va="center")
ax.annotate("", xy=(-0.4, 0.45), xytext=(-0.4, 1.1), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.5))
ax.text(-0.3, 0.75, "$Q$", color=RED)
ax.annotate("", xy=(0.75, 0), xytext=(0.05, 0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=2.5))
ax.text(0.4, 0.28, "$W = Q$", ha="center", fontsize=9)
device(ax, 1.2, "R", "$Q_c + W$", "$Q_c$", "", up=True)
ax.set_title("no Kelvin-Planck → no Clausius", fontsize=10)
for ax in axs:
    ax.set_xlim(-1.3, 2.5)
    ax.set_ylim(-1.7, 1.7)
    bare(ax)
save(fig)

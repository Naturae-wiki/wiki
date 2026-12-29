import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# Main blocks of a microcontroller.
fig, a = plt.subplots(figsize=(9, 3.4))


def box(x, y, s, w=2.1):
    a.add_patch(plt.Rectangle((x - w / 2, y - .42), w, .84, fill=False, ec=INK, lw=1.4)); a.text(x, y, s, ha="center", va="center", fontsize=10)


a.plot([.2, 13.2], [2, 2], color=INK, lw=5); a.text(13.35, 2, "bus", va="center")
for x, s in ((1.5, "processor"), (4.2, "flash\n(program)"), (6.9, "RAM\n(data)"), (9.6, "interrupt\ncontroller"), (12.2, "DMA")):
    box(x, 3.2, s); a.plot([x, x], [2, 2.78], color=INK, lw=1.4)
P = ((1.5, "timers", "PWM outputs"), (4.2, "ADC", "analog inputs"), (6.9, "UART, SPI,\nI²C", "serial lines"), (9.6, "GPIO", "digital pins"), (12.2, "watchdog", ""))
for x, s, p in P:
    box(x, .8, s); a.plot([x, x], [1.22, 2], color=INK, lw=1.4)
    if p:
        a.annotate("", xy=(x, -.35), xytext=(x, .38), arrowprops=dict(arrowstyle={"timers": "-|>", "ADC": "<|-"}.get(s, "<|-|>"), lw=1.3, color=INK))
        a.text(x, -.62, p, ha="center", va="center", fontsize=9.5)
a.plot([9.6, 9.6], [3.62, 3.95], color=RED, lw=1.4); a.plot([9.6, 1.5], [3.95, 3.95], color=RED, lw=1.4)
a.annotate("", xy=(1.5, 3.62), xytext=(1.5, 3.95), arrowprops=dict(arrowstyle="-|>", lw=1.4, color=RED, shrinkA=0, shrinkB=0)); a.text(5.5, 4.13, "interrupt request", ha="center", color=RED, fontsize=9.5)
a.set(xlim=(0, 14.2), ylim=(-.9, 4.4)); a.axis("off")
fig.tight_layout(); save(fig)

"""Vertebral types of the mouse predicted by the rule 'the most posterior Hox group present decides',
for the normal animal and without group 10 or group 11. Anterior borders: group 6 at vertebra 8, group 10 at 21,
group 11 at 27; the tail is taken to start at 31. Used by
developmental-biology/patterning-and-differentiation/hox-genes.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

BORDER = {6: (8, "T"), 10: (21, "L"), 11: (27, "S")}
TAIL, N = 31, 33


def identity(v, missing=()):
    if v >= TAIL:
        return "tail"
    present = [g for g, (a, _) in BORDER.items() if v >= a and g not in missing]
    return BORDER[max(present)][1] if present else "C"


def runs(missing=()):
    out = []
    for v in range(1, N + 1):
        k = identity(v, missing)
        if out and out[-1][0] == k:
            out[-1][2] = v
        else:
            out.append([k, v, v])
    return out


COL = {"C": OCHRE, "T": BLUE, "L": GREEN, "S": RED, "tail": INK}
fig = Svg(660, 330, font=13)
X0, S = 136, 15.3
px = lambda v: X0 + S * (v - 1)
fig.text(12, 22, "Where groups are active", anchor="start", weight="bold")
for i, (g, (a, _)) in enumerate(BORDER.items()):
    y = 38 + 24 * i
    fig.text(X0 - 10, y + 12, f"Hox group {g}", anchor="end")
    fig.rect(px(a), y, px(N + 1) - px(a), 15, fill="#d9d2c4", stroke=INK, width=1.2)
    fig.text(px(a) - 6, y + 12, f"from vertebra {a}", anchor="end") if a > 10 else None
fig.text(12, 134, "Predicted vertebrae", anchor="start", weight="bold")
for i, (name, miss) in enumerate((("normal", ()), ("no group 10", (10,)), ("no group 11", (11,)))):
    y = 156 + 46 * i
    fig.text(X0 - 10, y + 11, name, anchor="end")
    for k, a, b in runs(miss):                         # one path per run: boxes, and ribs if thoracic
        d = "".join(f"M{px(v):.1f} {y}h{S - 2.5:.1f}v14h-{S - 2.5:.1f}z" for v in range(a, b + 1))
        if k == "T":
            d += "".join(f"M{px(v) + S / 2 - 1:.1f} {y + 14}v11" for v in range(a, b + 1))
        fig.raw(f'<path d="{d}" fill="none" stroke="{COL[k]}" stroke-width="1.6"/>')
    for k, a, b in runs(miss):
        label = "tail" if k == "tail" else f"{b - a + 1} {k}"
        fig.text((px(a) + px(b + 1)) / 2, y - 5, label, color=COL[k], weight="bold")
    print(name, runs(miss))
fig.text(330, 296, "C cervical, T thoracic (with ribs, drawn as strokes), L lumbar, S sacral")
fig.text(330, 318, "Rule: the most posterior group present decides")
fig.save(__file__)

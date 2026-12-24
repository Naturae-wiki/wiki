"""Approximate time ranges of selected hominins with brain volumes (cm3).

Rounded ages in Ma. Used by content/evolutionary-biology/history-of-life/human-evolution.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

ROWS = [("Sahelanthropus", "", 7.1, 6.9, OCHRE), ("Orrorin", "", 6.1, 5.8, OCHRE),
        ("Ardipithecus", "", 5.6, 4.4, OCHRE), ("Australopithecus afarensis", "380-450", 3.9, 2.9, GREEN),
        ("Australopithecus africanus", "about 500", 3.0, 2.0, GREEN), ("Paranthropus", "", 2.7, 1.1, BLUE),
        ("Homo habilis", "600-750", 2.3, 1.6, RED), ("Homo erectus", "775-1100", 1.9, 0.1, RED),
        ("Homo neanderthalensis", "1200-1400", 0.4, 0.04, RED), ("Homo sapiens", "1130-1260", 0.3, 0, RED)]
fig = Svg(660, 370)
x = lambda ma: 640 - ma * 50
for m in range(0, 8):
    fig.line(x(m), 30, x(m), 325, "#d5cdbf", 1)
    fig.text(x(m), 343, str(m), 13)
fig.line(x(7.4), 325, x(0), 325)
fig.text(x(3.7), 363, "age (Ma)", 13)
for i, (name, brain, a, b, c) in enumerate(ROWS):
    y = 44 + 29 * i
    fig.text(12, y + 5, name, 13, anchor="start", italic=True)
    fig.rect(x(a), y - 8, x(b) - x(a), 16, fill=c, stroke=INK, width=0.8)
    if brain:
        fig.text(x(a) - 8, y + 5, brain, 13, anchor="end", box=True)
fig.save(__file__)

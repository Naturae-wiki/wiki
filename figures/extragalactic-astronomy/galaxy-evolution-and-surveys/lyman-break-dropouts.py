"""Schematic galaxy spectra at three redshifts behind five wide near-infrared filters, showing which
filters go dark because of the Lyman-alpha break, and an older galaxy at lower redshift as impostor.

Used by content/extragalactic-astronomy/galaxy-evolution-and-surveys/high-redshift-galaxies.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

LYA, BALMER = 0.121567, 0.3646                                  # micrometres
BANDS = [("0.9", 0.80, 1.00), ("1.15", 1.01, 1.28), ("1.5", 1.33, 1.67), ("2.0", 1.76, 2.23), ("2.8", 2.42, 3.13)]
L0, L1, X0, X1 = 0.7, 3.3, 150, 690


def X(lam):
    return X0 + (lam - L0) / (L1 - L0) * (X1 - X0)


d = Diagram(720, 420)
top, bottom, row = 48, 372, 78
for name, a, b in BANDS:
    d.lines.append(f'<rect x="{X(a):.1f}" y="{top}" width="{X(b) - X(a):.1f}" height="{bottom - top}" '
                   f'fill="{PALE["grey"]}"/>')              # under the spectra
    d.text((X(a) + X(b)) / 2, top - 12, name, size=13)
d.text(12, top - 12, "filter (μm)", size=13, anchor="start")

rows = [("z = 7.3", 7.3, LYA, 0, RED), ("z = 10.5", 10.5, LYA, 0, RED), ("z = 14.2", 14.2, LYA, 0, RED),
        ("z = 4.1", 4.1, BALMER, 0.3, BLUE)]
for i, (name, z, edge, low, col) in enumerate(rows):
    base = top + (i + 1) * row
    full = 34
    e = edge * (1 + z)
    d.line([(X0, base), (X1, base)], color=GREY, lw=1)
    d.line([(X0, base - low * full), (X(e), base - low * full), (X(e), base - full), (X1, base - full)],
           color=col, lw=2.5, dash="7 4" if low else None)
    d.text(12, base - 26, name, size=15, anchor="start", bold=True)
    d.text(12, base - 8, "old galaxy" if low else "young galaxy", size=12, anchor="start")
    for _, a, b in BANDS:
        seen = min(1, max(0, (b - e) / (b - a)))                # part of the band beyond the break
        mean = seen + (1 - seen) * low
        word = "dark" if mean < 0.02 else "faint" if mean < 0.55 else "seen"
        d.text((X(a) + X(b)) / 2, base - 47, word, size=12, bold=word == "dark")
d.line([(X0, bottom), (X1, bottom)])
for t in (1, 1.5, 2, 2.5, 3):
    d.line([(X(t), bottom), (X(t), bottom + 5)])
    d.text(X(t), bottom + 16, f"{t:g}", size=12)
d.text((X0 + X1) / 2, bottom + 36, "observed wavelength (μm)", size=13)
d.save(__file__)

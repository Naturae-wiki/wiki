"""Cranial nerves with their openings in the skull, and the 31 spinal nerves with their plexuses.

Left: rows are grouped by opening, so V appears three times, once for each division; symbols give the
kinds of fibres. Right: one box for each pair of spinal nerves, with the plexus formed by its ventral rami.
Used by content/anatomy/nervous-and-endocrine-systems/cranial-and-spinal-nerves.md.
Run: python figures/anatomy/nervous-and-endocrine-systems/cranial-and-spinal-nerves.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 760, 478
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}">']


def text(x, y, s, anchor="start", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def box(x, y, w, h, fill, op):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" fill-opacity="{op}" '
               f'stroke="{INK}" stroke-width=".8"/>')


def mark(kind, x, y):
    if kind == "S":
        out.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{BLUE}"/>')
    elif kind == "M":
        out.append(f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="{RED}"/>')
    else:
        out.append(f'<path d="M{x} {y - 5}l5 9h-10z" fill="{GREEN}"/>')


B = ' font-weight="bold"'
text(10, 16, "Cranial nerves and where they leave the cranial cavity", extra=B)
GROUPS = [
    ("cribriform plate", [("I olfactory", "S", "smell")]),
    ("optic canal", [("II optic", "S", "sight")]),
    ("superior|orbital|fissure", [("III oculomotor", "MP", "most eye muscles, pupil"), ("IV trochlear", "M", "superior oblique"),
                                  ("V1 ophthalmic", "S", "forehead, cornea"), ("VI abducens", "M", "lateral rectus")]),
    ("foramen rotundum", [("V2 maxillary", "S", "cheek, upper teeth")]),
    ("foramen ovale", [("V3 mandibular", "SM", "lower jaw, chewing")]),
    ("internal|acoustic meatus", [("VII facial", "SMP", "facial expression, taste"),
                                  ("VIII vestibulocochlear", "S", "hearing, balance")]),
    ("jugular|foramen", [("IX glossopharyngeal", "SMP", "back of tongue, pharynx"),
                         ("X vagus", "SMP", "larynx, chest, abdomen"), ("XI accessory", "M", "shoulder, neck turn")]),
    ("hypoglossal canal", [("XII hypoglossal", "M", "tongue muscles")]),
]
RH, y = 28, 28
for k, (hole, rows) in enumerate(GROUPS):
    h = RH * len(rows)
    box(10, y + 2, 122, h - 4, OCHRE, .3 if k % 2 else .14)
    parts = hole.split("|")
    for i, p in enumerate(parts):
        text(71, round(y + h / 2 + 4 + 13 * (i - (len(parts) - 1) / 2)), p, "middle")
    for i, (name, kinds, task) in enumerate(rows):
        c = round(y + RH * (i + .5))
        out.append(f'<path d="M132 {c}H146" stroke="{INK}"/>')
        text(150, c + 4, name)
        for j, q in enumerate("SMP"):
            if q in kinds:
                mark(q, 292 + 15 * j, c)
        text(338, c + 4, task)
    y += h
for x, q, s in ((14, "S", "sensory"), (92, "M", "motor"), (158, "P", "parasympathetic")):
    mark(q, x, 440)
    text(x + 9, 444, s)
text(10, 466, "V appears three times: its divisions leave by three openings.")

# ---- spinal nerves
X, Y0, S = 548, 34, 13
text(520, 16, "Spinal nerves: 31 pairs", extra=B)
SEG = [f"{r}{i}" for r, n in (("C", 8), ("T", 12), ("L", 5), ("S", 5), ("Co", 1)) for i in range(1, n + 1)]
assert len(SEG) == 31
COL = {"C": BLUE, "T": OCHRE, "L": GREEN, "S": RED, "Co": INK}
top = {}
for n, s in enumerate(SEG):
    r = s.rstrip("0123456789")
    top[s] = Y0 + S * n + 2 * "CTLS".find(r[0]) if r != "Co" else Y0 + S * n + 8
    box(X, top[s], 30, S, COL[r], .3)
    if s in ("C1", "C5", "C8", "T1", "T12", "L1", "L4", "L5", "S1", "S4", "S5", "Co1"):
        text(X - 5, top[s] + 11, s, "end")
for a, b, x, col, lines in (
        ("C1", "C4", 584, BLUE, ("cervical plexus:", "neck, diaphragm")),
        ("C5", "T1", 592, RED, ("brachial plexus:", "upper limb")),
        ("T2", "T12", 584, INK, ("no plexus: intercostal", "nerves, chest and", "abdominal wall")),
        ("L1", "L4", 592, GREEN, ("lumbar plexus: front and", "inner side of thigh")),
        ("L4", "S4", 584, BLUE, ("sacral plexus: buttock,", "back of thigh, leg, foot,", "pelvic floor"))):
    y1, y2 = top[a] + 2, top[b] + S - 2
    out.append(f'<path d="M{x - 4} {y1}H{x}V{y2}H{x - 4}" fill="none" stroke="{col}" stroke-width="2"/>')
    m = (y1 + y2) / 2 + 4 - 7 * (len(lines) - 1)
    for i, s in enumerate(lines):
        text(604, round(m + 14 * i), s)
text(520, 466, "L4 serves two plexuses.")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

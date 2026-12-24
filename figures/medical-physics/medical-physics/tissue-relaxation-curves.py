"""Relaxation of the magnetization in four brain tissues at 1.5 T.

Left: longitudinal recovery M_z / M_0 = 1 - exp(-t / T1) after a 90 degree pulse.
Right: transverse decay M_xy / M_0 = exp(-t / T2).
Approximate relaxation times at 1.5 T (ms), from the table in Wikipedia's "Relaxation (NMR)":
white matter T1 780, T2 90; grey matter 920, 100; cerebrospinal fluid 4200, 2100;
fat 250, 70. The marked times are the TR of a T1-weighted scan (500 ms) and the TE of a
T2-weighted scan (100 ms) used in the page's worked example.
Used by content/medical-physics/medical-physics/magnetic-resonance-imaging.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/medical-physics/medical-physics/tissue-relaxation-curves.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
TISSUES = [  # name, T1 ms, T2 ms, colour, dash
    ("white matter", 780, 90, RED, ""),
    ("grey matter", 920, 100, BLUE, "7 4"),
    ("CSF", 4200, 2100, GREEN, "2 3"),
    ("fat", 250, 70, OCHRE, "10 3 2 3"),
]
W, H = 680, 370
PANELS = [  # x0, x1, t_max (ms), kind, marker time, marker label
    (60, 320, 3000, "T1", 500, "TR = 500 ms"),
    (400, 660, 300, "T2", 100, "TE = 100 ms"),
]
Y0, Y1 = 270, 40


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/>')


gy = lambda m: Y0 - (Y0 - Y1) * m
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
for x0, x1, tmax, kind, tmark, mlabel in PANELS:
    gx = lambda t: x0 + (x1 - x0) * t / tmax
    parts += [seg(x0, Y0, x1 + 6, Y0), seg(x0, Y0, x0, Y1 - 8)]
    step = tmax // 6
    for i in range(7):
        t = i * step
        lab = f"{t / 1000:g}" if kind == "T1" else f"{t}"
        parts += [seg(gx(t), Y0, gx(t), Y0 + 4), text(gx(t), Y0 + 17, lab, INK, 11)]
    for m in (0, 0.5, 1):
        parts += [seg(x0 - 4, gy(m), x0, gy(m)), text(x0 - 8, gy(m) + 4, f"{m:g}", INK, 11, "end")]
    unit = "time after the pulse (s)" if kind == "T1" else "time after the pulse (ms)"
    parts.append(text((x0 + x1) / 2, Y0 + 38, unit, INK, 12))
    title = "longitudinal recovery, M_z / M_0" if kind == "T1" else "transverse decay, M_xy / M_0"
    parts.append(text((x0 + x1) / 2, Y1 - 18, title, INK, 13))
    parts.append(seg(gx(tmark), Y0, gx(tmark), Y1, INK, 1, "2 3"))
    parts.append(text(gx(tmark) + 4, gy(0.03), mlabel, INK, 11, "start"))
    for name, t1, t2, colour, dash in TISSUES:
        pts = []
        for i in range(61):
            t = tmax * i / 60
            m = 1 - math.exp(-t / t1) if kind == "T1" else math.exp(-t / t2)
            pts.append(f"{gx(t):.0f},{gy(m):.0f}")
        d = f' stroke-dasharray="{dash}"' if dash else ""
        parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{colour}" '
                     f'stroke-width="2.2"{d}/>')
# Legend in two columns below both panels.
for i, (name, t1, t2, colour, dash) in enumerate(TISSUES):
    lx, y = (90 if i % 2 == 0 else 400), 336 + 20 * (i // 2)
    parts += [seg(lx, y, lx + 30, y, colour, 2.2, dash),
              text(lx + 36, y + 4, f"{name} (T1 {t1}, T2 {t2} ms)", colour, 11, "start")]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")

"""The delayed reaction in the skin, step by step, and why recruitment rather than division fills it.

Division curve: 2**((t - 48)/8) from 48 h on, i.e. first division after 2 days, then every 8 h (illustrative).
Used by content/immunology/immune-disorders/delayed-type-hypersensitivity.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immune-disorders/delayed-type-reaction.py
"""
from math import log2
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 420
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}">',
     f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, c=INK, anchor="start", bold=False, size=11):
    o.append(f'<text x="{x}" y="{y}"' + (f' fill="{c}"' if c != INK else "")
             + (f' text-anchor="{anchor}"' if anchor != "start" else "")
             + (' font-weight="bold"' if bold else "") + (f' font-size="{size}"' if size != 11 else "") + f'>{s}</text>')


def path(d, c=INK, w=1.6, dash="", fill="none", arrow=False):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else "")
             + (' marker-end="url(#a)"' if arrow else "") + "/>")


def box(x, y, w, h, c, op=0.1):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.5"/>')


def cell(x, y, r, c, op=0.18):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.6"/>')


def ab(x, y, c=BLUE, up=True, s=1):
    """A Y-shaped antibody; (x, y) is the foot of the stem, arms point up (or down)."""
    k = -s if up else s
    path(f"M{x} {y}V{y + 9 * k}M{x} {y + 9 * k}L{x - 7 * s} {y + 17 * k}M{x} {y + 9 * k}L{x + 7 * s} {y + 17 * k}", c, 2.2)


text(8, 20, "Tuberculin in the skin of a person with memory T cells", INK, "start", True, 12)
X = (8, 178, 348, 518)
T = (("0 to 6 h", "local cells sense the", "antigen, in anyone"), ("6 to 24 h", "a few memory T cells", "find peptide on MHC"),
     ("24 to 48 h", "interferon gamma, TNF;", "vessels let cells in"), ("48 to 72 h", "crowd of T cells and", "macrophages: firm lump"))
CELLS = (((40, 0), (100, 0)), ((40, 0), (74, 1), (112, 0)), ((26, 0), (50, 1), (76, 0), (100, 1), (128, 0)), ())
for i, x in enumerate(X):
    box(x, 32, 154, 168, INK, 0.02)
    text(x + 77, 50, T[i][0], INK, "middle", True, 12)
    text(x + 77, 178, T[i][1], INK, "middle")
    text(x + 77, 192, T[i][2], INK, "middle")
    lift = (0, 0, 5, 16)[i]
    path(f"M{x + 4} 84Q{x + 77} {84 - 2 * lift} {x + 150} 84", OCHRE, 5)
    o.append(f'<ellipse cx="{x + 77}" cy="154" rx="66" ry="{(5, 6, 8, 9)[i]}" fill="{RED}" fill-opacity="0.12" stroke="{RED}" stroke-width="1.5"/>')
    for dx, dy in ((66, 100), (82, 106), (72, 112)):
        o.append(f'<rect x="{x + dx}" y="{dy}" width="6" height="6" fill="{INK}"/>')
    pts = CELLS[i] or tuple((20 + 19 * j, (j + k) % 3 == 0, 98 + 16 * k) for k in range(3) for j in range(7))
    for p in pts:
        cx, t = p[0], p[1]
        cy = p[2] if len(p) > 2 else 128
        if len(p) > 2 and 58 < cx < 98 and cy < 120:
            continue
        cell(x + cx, cy, 6 if t else 8, GREEN if t else RED, 0.75 if t else 0.2)
for i in range(3):
    path(f"M{X[i] + 155} 120H{X[i + 1] - 2}", arrow=True)
cell(16, 218, 8, RED, 0.2)
text(30, 222, "macrophage or dendritic cell")
cell(216, 218, 6, GREEN, 0.75)
text(228, 222, "T cell")
o.append(f'<rect x="284" y="214" width="7" height="7" fill="{INK}"/>')
text(297, 222, "antigen")
path("M362 218H384", OCHRE, 5)
text(392, 222, "skin surface")
o.append(f'<ellipse cx="498" cy="218" rx="14" ry="5" fill="{RED}" fill-opacity="0.12" stroke="{RED}" stroke-width="1.5"/>')
text(518, 222, "small vessel")
# plot
text(8, 254, "Could the T cells simply multiply on the spot? (number, log scale)", INK, "start", True, 12)
L, R, TT, B = 60, 380, 272, 378


def px(t):
    return L + (R - L) * t / 96


def py(n):
    return B - (B - TT) * log2(n) / 6


path(f"M{L} {TT - 4}V{B}H{R + 4}")
o.append(f'<rect x="{px(48):.0f}" y="{TT}" width="{px(72) - px(48):.0f}" height="{B - TT}" fill="{OCHRE}" fill-opacity="0.18"/>')
for t in (0, 24, 48, 72, 96):
    path(f"M{px(t):.0f} {B}v5")
    text(round(px(t)), B + 17, t, INK, "middle")
for n in (1, 4, 16, 64):
    path(f"M{L - 5} {py(n):.0f}h5")
    text(L - 8, round(py(n)) + 4, f"x {n}", INK, "end")
text((L + R) // 2, B + 33, "hours after the antigen", INK, "middle")
path("M" + "L".join(f"{px(t):.0f} {py(max(1, 2 ** ((t - 48) / 8))):.0f}" for t in (0, 48, 72, 96)), GREEN, 2.6)
text(round(px(60)), 286, "reading", OCHRE, "middle", True)
text(400, 282, "T cells start to divide only after 2 to 3 days.")
text(400, 298, "Drawn: start at 48 h, then one division every 8 h.")
text(400, 322, f"At 48 h: x {2 ** 0}.  At 72 h: x {2 ** (24 // 8)}.", GREEN, "start", True, 12)
text(400, 346, "The lump is already firm at 48 h, so its cells")
text(400, 362, "must have come mostly from the blood.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

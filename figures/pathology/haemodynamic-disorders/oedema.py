"""Oedema: where fluid balance fails, and net Starling pressure in five situations.

Net pressure = (Pc - Pi) - s (pc - pi), in mmHg; round illustrative values.
Used by content/pathology/haemodynamic-disorders/oedema.md

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 330
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for k, c in (("b", BLUE), ("g", GREEN), ("r", RED)):
    o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="9" markerHeight="9" '
             f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')


def text(x, y, s, anchor="middle", extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{s}</text>')


def path(d, c=INK, w=1.4, extra="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {extra}/>')


def badge(x, y, n):
    o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="white" stroke="{INK}" stroke-width="1.4"/>')
    text(x, y + 4, n, extra='font-weight="bold"')


B = 'font-weight="bold"'
S = 'font-size="11"'
# ---- left: capillary, tissue, lymph
text(155, 18, "tap and drain", extra=B)
o.append(f'<rect x="10" y="32" width="296" height="236" rx="6" fill="#f3ece4"/>')
o.append('<rect x="10" y="62" width="296" height="48" fill="#f1d9d4"/>')
path("M10 62H306", RED, 2.5)
path("M10 110H168M196 110H306", RED, 2.5)
path("M168 110l3 7M196 110l-3 7", RED, 2)
text(20, 54, "capillary", "start", S)
path("M20 86H60", RED, 2, 'marker-end="url(#r)"')
for x, y in ((112, 76), (128, 98), (146, 80), (206, 76), (222, 96), (182, 128), (190, 146)):
    o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{OCHRE}" stroke="{INK}" stroke-width=".8"/>')
text(238, 90, "protein", "start", S)
for x in (40, 84, 262):
    path(f"M{x} 104V146", BLUE, 2.2, 'marker-end="url(#b)"')
path("M181 104V166", BLUE, 4, 'marker-end="url(#b)"')
text(24, 172, "tissue", "start", S)
text(24, 186, "(interstitium)", "start", S)
# lymph vessel: blind end on the left
path("M306 212H140Q118 212 118 229Q118 246 140 246H306", GREEN, 2.5, f="#e6edde")
path("M150 229H290", GREEN, 2.2, 'marker-end="url(#g)"')
path("M130 176V206", BLUE, 2.2, 'marker-end="url(#b)"')
text(24, 233, "lymph vessel", "start", S)
badge(76, 86, "1")
badge(166, 90, "2")
badge(214, 132, "3")
badge(232, 229, "4")
text(10, 288, "1 pressure up; 2 protein down;", "start", S)
text(10, 304, "3 wall leaky; 4 drainage blocked", "start", S)


# ---- right: net pressure bars
def net(pc, pi, s, oc, oi):
    return (pc - pi) - s * (oc - oi)


ROWS = [("rest", net(19, -1, .95, 25, 6), None),
        ("1 venous pressure up", net(29, -1, .95, 25, 6), net(29, 3, .95, 25, 3)),
        ("2 albumin down", net(19, -1, .95, 10, 6), net(19, 3, .95, 10, 2)),
        ("3 leaky wall", net(19, -1, .40, 25, 15), None),
        ("4 lymph blocked", net(19, -1, .95, 25, 6), None)]
X0, K = 472, 10
text(510, 18, "net pressure outwards (mmHg)", extra=B)
y = 40
for name, a, b in ROWS:
    text(X0 - 8, y + 14, name, "end", S)
    o.append(f'<rect x="{X0}" y="{y}" width="{round(a * K)}" height="18" fill="{BLUE}"/>')
    text(X0 + round(a * K) + 5, y + 14, f"{a:.4g}", "start", S)
    if b:
        o.append(f'<rect x="{X0}" y="{y + 21}" width="{round(b * K)}" height="14" fill="white" stroke="{BLUE}" '
                 f'stroke-width="1.6" stroke-dasharray="4 2"/>')
        text(X0 + round(b * K) + 5, y + 32, f"{b:.4g}, adapted", "start", S)
        y += 16
    y += 36
path(f"M{X0} 34V{y - 8}", INK, 1.4)
text(340, y + 16, "solid: at once; dashed: after tissue protein is", "start", S)
text(340, y + 32, "diluted and tissue pressure has risen", "start", S)
text(340, y + 52, "4: filtration is normal, but nothing removes it", "start", S)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")

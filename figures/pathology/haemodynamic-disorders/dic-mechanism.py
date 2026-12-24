"""Mechanism of disseminated intravascular coagulation (DIC) as a flow chart.

A trigger exposes tissue factor in the circulation, thrombin is generated everywhere, and three
consequences follow: fibrin microthrombi in small vessels (ischaemia, organ damage, sheared red
cells), consumption of platelets, clotting factors and natural anticoagulants, and secondary
fibrinolysis that produces fibrin degradation products. The last two lead to bleeding, so the
thrombotic and the haemorrhagic arms run at the same time. Box borders differ in dash pattern as
well as colour.
Used by content/pathology/haemodynamic-disorders/disseminated-intravascular-coagulation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/pathology/haemodynamic-disorders/dic-mechanism.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 520
LINE = 16                  # line spacing inside boxes, px
PAD = 10                   # vertical padding inside boxes, px

# name: (centre x, top y, width, lines, colour, dash pattern, bold first line?)
BOXES = {
    "trigger": (340, 10, 420, ["Trigger", "sepsis, major trauma, cancer, obstetric complications"],
                INK, "", True),
    "tf": (340, 84, 460, ["Tissue factor exposed to blood",
                          "on activated monocytes, damaged endothelium, injured tissue"],
           INK, "", True),
    "thrombin": (340, 158, 360, ["Thrombin generated throughout the circulation",
                                 "and not kept local by the natural brakes"], INK, "", True),
    "micro": (110, 250, 200, ["Fibrin microthrombi", "in small vessels,", "trapping platelets"],
              RED, "", True),
    "consume": (340, 250, 200, ["Consumption", "of platelets, fibrinogen,", "clotting factors,",
                                "antithrombin, protein C"], OCHRE, "8 4", True),
    "lysis": (570, 250, 200, ["Secondary fibrinolysis", "plasmin cuts fibrin into",
                              "FDPs and D-dimer;", "FDPs are anticoagulant"], BLUE, "2 3", True),
    "organ": (110, 370, 200, ["Ischaemia", "organ dysfunction;", "red cells sheared:",
                              "schistocytes"], RED, "", True),
    "bleed": (452, 370, 330, ["Bleeding", "into the skin, urine and stool,", "as platelets and factors are used up"],
              BLUE, "", True),
}


def height(lines):
    return 2 * PAD + LINE * len(lines)


def edge(name, side):
    """Pixel point (x, y) at the middle of the top or bottom edge of a box."""
    cx, top, w, lines, *_ = BOXES[name]
    return (cx, top) if side == "top" else (cx, top + height(lines))


def arrow(p, q, colour=INK, dash=""):
    """Straight arrow from p to q with a small filled head at q (integer coordinates)."""
    (x0, y0), (x1, y1) = p, q
    dx, dy = x1 - x0, y1 - y0
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    head = (f"{x1},{y1} {round(bx - 4 * uy)},{round(by + 4 * ux)} "
            f"{round(bx + 4 * uy)},{round(by - 4 * ux)}")
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x0} {y0}L{round(bx)} {round(by)}" stroke="{colour}" stroke-width="1.6"'
            f'{style}/><polygon points="{head}" fill="{colour}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

for cx, top, w, lines, colour, dash, bold in BOXES.values():
    h = height(lines)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<rect x="{cx - w // 2}" y="{top}" width="{w}" height="{h}" rx="6" '
               f'fill="#faf6f1" stroke="{colour}" stroke-width="2"{style}/>')
    for i, text in enumerate(lines):
        weight = ' font-weight="bold"' if bold and i == 0 else ""
        fill = f' fill="{colour}"' if i == 0 else ""
        out.append(f'<text x="{cx}" y="{top + PAD + 12 + LINE * i}" text-anchor="middle"'
                   f'{weight}{fill}>{text}</text>')

out.append(arrow(edge("trigger", "bottom"), edge("tf", "top")))
out.append(arrow(edge("tf", "bottom"), edge("thrombin", "top")))
tb = edge("thrombin", "bottom")
for name in ("micro", "consume", "lysis"):
    out.append(arrow((tb[0] + {"micro": -60, "consume": 0, "lysis": 60}[name], tb[1]),
                     edge(name, "top")))
out.append(arrow(edge("micro", "bottom"), edge("organ", "top"), RED))
cb, lb = edge("consume", "bottom"), edge("lysis", "bottom")
bt = edge("bleed", "top")
out.append(arrow(cb, (bt[0] - 70, bt[1]), OCHRE, "8 4"))
out.append(arrow(lb, (bt[0] + 70, bt[1]), BLUE, "2 3"))
# side link: microthrombi use up platelets and factors
mx = BOXES["micro"][0] + BOXES["micro"][2] // 2
cxl = BOXES["consume"][0] - BOXES["consume"][2] // 2
out.append(arrow((mx, 290), (cxl, 290), RED))

# bottom caption of the two arms
yb = BOXES["bleed"][1] + height(BOXES["bleed"][3]) + 26
out.append(f'<text x="110" y="{yb + 10}" text-anchor="middle" font-weight="bold" fill="{RED}">'
           f'thrombotic arm</text>')
out.append(f'<text x="452" y="{yb}" text-anchor="middle" font-weight="bold" fill="{BLUE}">'
           f'haemorrhagic arm</text>')
out.append(f'<text x="452" y="{yb + 18}" text-anchor="middle">in sepsis, PAI-1 rises and fibrinolysis'
           f' is damped, so</text>')
out.append(f'<text x="452" y="{yb + 34}" text-anchor="middle">thrombosis and organ damage dominate'
           f' over bleeding</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

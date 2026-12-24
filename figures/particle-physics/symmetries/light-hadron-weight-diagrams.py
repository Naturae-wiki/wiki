"""Weight diagrams of the light hadron multiplets in the (I3, Y) plane.

Spin-0 mesons (octet plus singlet), spin-1/2 baryon octet, spin-3/2 baryon decuplet.
Used by content/particle-physics/symmetries/hadron-multiplets.md.
Run: python figures/particle-physics/symmetries/light-hadron-weight-diagrams.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 700, 300
Y0, SX, SY = 122, 38, 58
HEX = [(-1, 1), (1, 1), (2, 0), (1, -1), (-1, -1), (-2, 0)]
PANELS = [
    (125, GREEN, ' stroke-dasharray="6 3"', "mesons, spin 0", HEX,
     {(-1, 1): "K⁰", (1, 1): "K⁺", (-2, 0): "π⁻", (2, 0): "π⁺", (0, 0): "π⁰ η η′",
      (-1, -1): "K⁻", (1, -1): "K̄⁰"}, 3),
    (345, BLUE, "", "baryons, spin 1/2", HEX,
     {(-1, 1): "n", (1, 1): "p", (-2, 0): "Σ⁻", (2, 0): "Σ⁺", (0, 0): "Σ⁰ Λ",
      (-1, -1): "Ξ⁻", (1, -1): "Ξ⁰"}, 2),
    (572, RED, "", "baryons, spin 3/2", [(-3, 1), (3, 1), (0, -2)],
     {(-3, 1): "Δ⁻", (-1, 1): "Δ⁰", (1, 1): "Δ⁺", (3, 1): "Δ⁺⁺", (-2, 0): "Σ*⁻", (0, 0): "Σ*⁰",
      (2, 0): "Σ*⁺", (-1, -1): "Ξ*⁻", (1, -1): "Ξ*⁰", (0, -2): "Ω⁻"}, 1)]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" text-anchor="middle">']
for y in (1, 0, -1, -2):
    yy = Y0 - SY * y
    out.append(f'<path d="M30 {yy}H{W - 8}" stroke="{INK}" stroke-opacity=".3" stroke-dasharray="2 4"/>')
    out.append(f'<text x="20" y="{yy + 4}" font-size="11">{str(y).replace("-", "−")}</text>')
out.append('<text x="20" y="40" font-style="italic">Y</text>')
for cx, col, dash, title, outline, states, centre in PANELS:
    p = lambda w: (cx + SX * w[0], Y0 - SY * w[1])
    out.append(f'<text x="{cx}" y="16">{title}</text>')
    pts = " ".join("%d,%d" % p(w) for w in outline)
    out.append(f'<polygon points="{pts}" fill="none" stroke="{col}" stroke-width="1.8"{dash}/>')
    for w, name in states.items():
        # the charge must agree with Q = I3 + Y/2
        sup = name.split()[0]
        q = sup.count("⁺") - sup.count("⁻")
        assert name in "np" and q == 0 or 2 * q == w[0] + w[1], name
        x, y = p(w)
        for k in range(centre if w == (0, 0) else 1):
            dx = 10 * (k - (centre - 1) / 2) if w == (0, 0) else 0
            out.append(f'<circle cx="{x + dx:g}" cy="{y}" r="4" fill="{col}"/>')
        # labels sit outside the outline: above the top row, beside the sides, below the bottom row
        if w[1] == 1 or w == (0, 0):
            lx, ly, anchor = x, y - 11, "middle"
        elif w[1] == -1 and len(outline) == 6 or w[1] == -2:
            lx, ly, anchor = x, y + 20, "middle"
        else:
            lx, ly, anchor = (x + 9, y + 15, "start") if w[0] > 0 else (x - 9, y + 15, "end")
        out.append(f'<text x="{lx:g}" y="{ly}" text-anchor="{anchor}">{name.replace("K̄", "K")}</text>')
        if "K̄" in name:  # bar of the anti-kaon, drawn because fonts misplace it
            out.append(f'<path d="M{lx - 8:g} {ly - 12}h9" stroke="{INK}" stroke-width="1.3"/>')
    n = 3 if len(outline) == 3 else 2
    out.append(f'<path d="M{cx - SX * n} 262H{cx + SX * n}' + "".join(
        f"M{cx + SX * i} 262v4" for i in range(-n, n + 1)) + f'" stroke="{INK}" fill="none"/>')
    lab = {-3: "−3/2", -2: "−1", -1: "−1/2", 0: "0", 1: "1/2", 2: "1", 3: "3/2"}
    out += [f'<text x="{cx + SX * i}" y="278" font-size="11">{lab[i]}</text>' for i in range(-n, n + 1)]
    out.append(f'<text x="{cx}" y="295" font-size="12"><tspan font-style="italic">I</tspan>₃</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

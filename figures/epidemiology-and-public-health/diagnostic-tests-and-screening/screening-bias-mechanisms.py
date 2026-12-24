"""Three ways in which a useless screening test lengthens survival (all data invented).

A: lead time in one person. B: preclinical phases of 1 and 4 years, one of each starting
every year, crossed by a single screening day. C: extra diagnoses added to the same deaths.
Used by content/epidemiology-and-public-health/diagnostic-tests-and-screening/screening-biases.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/diagnostic-tests-and-screening/screening-bias-mechanisms.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 560
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
     f'<path d="M0 0V6" stroke="{OCHRE}" stroke-width="3"/></pattern></defs>']


def text(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}"{extra}>{s}</text>')


def line(d, c=INK, w=1, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{extra}/>')


B = ' font-weight="bold"'
# A: lead time
SCREEN, SYMPT, DEATH = 63, 67, 70
X = lambda age: 150 + 46 * (age - 61)
text(20, 20, "A. Lead time: the same person, the same day of death", extra=B)
for y, name, start in ((52, "No screening", SYMPT), (88, "Screening", SCREEN)):
    text(20, y + 4, name)
    line(f"M{X(61)} {y}H{X(DEATH)}")
    line(f"M{X(start)} {y}H{X(DEATH)}", BLUE, 7)
    o.append(f'<circle cx="{X(start)}" cy="{y}" r="7" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
    line(f"M{X(DEATH) - 6} {y - 6}l12 12m0 -12l-12 12", RED, 3)
    text(X(DEATH) + 14, y + 4, f"survival {DEATH - start} y")
text(X(SYMPT), 38, "diagnosis from symptoms", "middle")
text(X(SCREEN), 76, "diagnosis by the test", "middle")
line(f"M{X(SCREEN)} 104V110H{X(SYMPT)}V104", OCHRE, 2)
text((X(SCREEN) + X(SYMPT)) // 2, 125, f"lead time {SYMPT - SCREEN} y", "middle", OCHRE)
for a in (61, 63, 65, 67, 70):
    text(X(a), 144, f"age {a}" if a == 61 else a, "middle")

# B: length bias
DAY, FAST, SLOW = 6.0, 1, 4
text(20, 178, "B. Length: a test on one day meets mostly the slow cases", extra=B)
T = lambda t: round(150 + 42 * t)
found = {}
for g, (dur, c, y0, name) in enumerate(((FAST, RED, 200, "fast (1 year)"), (SLOW, BLUE, 280, "slow (4 years)"))):
    n = 0
    starts = [k + .5 for k in range(8)]
    text(20, y0 + 32, name, c=c)
    for i, s in enumerate(starts):
        hit = s <= DAY < s + dur
        n += hit
        y = y0 + 9 * i
        line(f"M{T(s)} {y}H{T(s + dur)}", c, 6 if hit else 2)
    found[name] = n
    text(T(8 + SLOW) - 8, y0 + 4, f"{n} of 8 found", "end", c)
print(found)
line(f"M{T(DAY)} 188V356", INK, 2, ' stroke-dasharray="6 4"')
text(T(DAY), 372, "day of the test", "middle")
text(T(0), 372, "thick: detectable that day", extra="")

# C: overdiagnosis
text(20, 408, "C. Overdiagnosis: more diagnoses, the same deaths", extra=B)
K = .33
for y, name, extra_cases in ((422, "No screening", 0), (462, "Screening", 400)):
    dead, alive = 500, 500
    x = 150
    text(20, y + 18, name)
    for n, fill, lab, c in ((dead, RED, f"{dead} died", "#fff"), (alive, BLUE, f"{alive} alive", "#fff"),
                            (extra_cases, "url(#h)", "", INK)):
        if n:
            w = round(n * K)
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="28" fill="{fill}" stroke="{INK}"/>')
            if lab:
                text(x + w // 2, y + 18, lab, "middle", c)
            x += w
    s = (alive + extra_cases) / (dead + alive + extra_cases)
    print(name, s)
    text(x + 8 if not extra_cases else 150, y + 18 if not extra_cases else y + 46,
         f"survival {100 * s:.0f} %" + (f" = 900 of 1400; hatched: {extra_cases} overdiagnosed, alive" if extra_cases else ""))
text(20, 540, "In A and C nobody lives longer. In B the test changes only which cases are counted.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")

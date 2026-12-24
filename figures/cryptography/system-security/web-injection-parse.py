"""One query built two ways from the same input: tokens seen by the SQL parser.
The tokens are computed with a small tokeniser from the page's own strings.
Used by content/cryptography/system-security/web-application-security.md"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREEN, PALE

name = "O'Brien"
TOK = re.compile(r"'[^']*'|\?|=|\w+|'.*$|\S")
glued = "SELECT id FROM patients WHERE surname = '" + name + "'"
bound = "SELECT id FROM patients WHERE surname = ?"
d = Diagram(780, 250)

def row(y, title, sql, verdict, color):
    d.text(20, y - 22, title, size=14, anchor="start", bold=True)
    x = 20
    seen = 0
    for t in TOK.findall(sql):
        w = 14 + 8.6 * len(t)
        value = t.startswith("'") or t == "?"
        stray = seen > 0
        if value: seen += 1
        fill = PALE["red"] if stray else PALE["green"] if value else PALE["grey"]
        d.box(x, y, w, 32, t, fill=fill, size=13, mono=True, lw=2.5 if stray else 1.2, stroke=RED if stray else INK)
        x += w + 5
    d.text(20, y + 50, verdict, size=13, anchor="start", color=color)
    return x

row(46, "Pasted into the text", glued, "The apostrophe in the name ends the value early; the outlined tokens are read as SQL.", RED)
x = row(158, "Bound to a placeholder", bound, "The statement is parsed before the value is supplied; the whole name is one value.", GREEN)
d.box(x + 75, 158, 14 + 8.6 * len(name), 32, name, fill=PALE["green"], size=13, mono=True, dash="4 3")
d.line([(x + 73, 174), (x, 174)], arrow=True)
d.text(x + 82 + 4.3 * len(name), 143, "value, sent separately", size=12)
d.save(__file__)

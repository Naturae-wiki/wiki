"""The statement area = w * h + 2 * 3 after each stage of a compiler. Tokens, tree, stack code and
folded code are computed here; the RISC-V lines are the page's hand translation.
Used by programming-languages/compilers/compilers-and-interpreters."""
import ast
import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

SRC = "area = w * h + 2 * 3"
SYM = {ast.Add: "+", ast.Mult: "*"}


def tup(n):
    if isinstance(n, ast.BinOp):
        return (SYM[type(n.op)], tup(n.left), tup(n.right))
    return n.id if isinstance(n, ast.Name) else n.value


def fold(t):
    if not isinstance(t, tuple):
        return t
    a, b = fold(t[1]), fold(t[2])
    if isinstance(a, int) and isinstance(b, int):
        return a + b if t[0] == "+" else a * b
    return (t[0], a, b)


def code(t):
    return code(t[1]) + code(t[2]) + [t[0]] if isinstance(t, tuple) else [f"push {t}"]


def value(t, env):
    if isinstance(t, tuple):
        a, b = value(t[1], env), value(t[2], env)
        return a + b if t[0] == "+" else a * b
    return env.get(t, t)


tree = tup(ast.parse(SRC).body[0].value)
d = Diagram(760, 460)
# source and tokens
d.text(16, 24, "Source text", bold=True, anchor="start")
d.box(140, 8, 210, 32, SRC, mono=True, size=14)
d.text(16, 82, "Tokens", bold=True, anchor="start")
x = 140
for t in re.findall(r"\w+|\S", SRC):
    w = 16 + 9 * len(t)
    d.box(x, 66, w, 32, t, fill=PALE["blue"], mono=True)
    x += w + 8
d.line([(245, 40), (245, 64)], arrow=True)
d.text(257, 52, "lexical analysis", size=12, anchor="start")
# tree
d.line([(245, 98), (245, 128)], arrow=True)
d.text(257, 112, "parsing, then semantic analysis", size=12, anchor="start")
d.text(16, 150, "Tree", bold=True, anchor="start")


def draw(t, x, y, dx):
    if isinstance(t, tuple):
        for child, sx in ((t[1], -1), (t[2], 1)):
            d.edge((x, y), (x + sx * dx, y + 50), r=16)
            draw(child, x + sx * dx, y + 50, dx / 2)
        d.node(x, y, t[0], r=16, fill=PALE["ochre"], mono=True)
    else:
        d.node(x, y, t, r=16, mono=True)


draw(tree, 245, 148, 72)
# interpreter branch
d.line([(345, 198), (440, 198)], arrow=True, dash="5 4")
d.text(392, 184, "interpreter", size=12)
v = value(tree, {"w": 4, "h": 5})
d.box(442, 180, 200, 36, f"value {v} for w = 4, h = 5", dash="5 4", size=13)
# code
top = 312


def column(x, title, lines, w, fill):
    d.text(x + w / 2, top - 14, title, bold=True, size=13)
    for i, s in enumerate(lines):
        d.text(x + 14, top + 14 + i * 18, s, mono=True, anchor="start", size=13)
    d.box(x, top, w, 18 * 7 + 10, fill=fill)


d.line([(229, 148), (80, 148), (80, 282)], arrow=True)
d.text(152, 136, "intermediate code", size=12)
column(16, "Stack code", code(tree), 164, PALE["grey"])
column(296, "Optimised", code(fold(tree)), 164, PALE["grey"])
column(576, "RISC-V", ["mul  a0, a0, a1", "addi a0, a0, 6"], 168, PALE["red"])
d.line([(180, 380), (294, 380)], arrow=True)
d.text(237, 366, "2 * 3 = 6", size=12)
d.line([(460, 380), (574, 380)], arrow=True)
d.text(517, 366, "registers", size=12)
d.save(__file__)

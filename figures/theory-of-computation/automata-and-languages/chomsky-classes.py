"""Left: the classes of the Chomsky hierarchy as nested boxes, with the machine for each and a
language that separates it from the next smaller one. Right: a shortest derivation of aabbcc in
the non-contracting grammar of the page, found by breadth-first search; the part rewritten next
is shaded. Used by theory-of-computation/automata-and-languages/chomsky-hierarchy."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

rules = [("S", "aSBC"), ("S", "aBC"), ("CB", "BC"), ("aB", "ab"), ("bB", "bb"), ("bC", "bc"), ("cC", "cc")]
word = "aabbcc"
back, todo = {"S": None}, ["S"]
for form in todo:
    for left, right in rules:
        for i in range(len(form)):
            if form.startswith(left, i):
                new = form[:i] + right + form[i + len(left):]
                if len(new) <= len(word) and new not in back:
                    back[new] = (form, i, left, right)
                    todo.append(new)
steps, form = [], word
while back[form]:
    steps.append(back[form])
    form = back[form][0]
steps.reverse()
print(len(back), steps)

d = Diagram(780, 400)
d.text(20, 16, "(a) Classes of languages", bold=True, size=15, anchor="start")
levels = [("type 0: recognisable", "Turing machine", "HALT", "#ffffff"),
          ("decidable", "Turing machine that always halts", "a diagonal language", PALE["grey"]),
          ("type 1: context-sensitive", "linear bounded automaton", "equal blocks of a, b and c", PALE["ochre"]),
          ("type 2: context-free", "pushdown automaton", "equal blocks of a and b", PALE["blue"]),
          ("type 3: regular", "finite automaton", "repetitions of ab", PALE["green"])]
H = 67
for i, (name, machine, example, fill) in enumerate(levels):
    x, y = 20 + 11 * i, 34 + H * i
    d.box(x, y, 440 - 22 * i, 358 - (H + 5) * i, fill=fill, r=10, dash="6 4" if i == 1 else None)
    d.text(x + 14, y + 16, name, bold=True, anchor="start")
    d.text(x + 14, y + 35, machine, size=13, anchor="start")
    d.text(x + 14, y + 53, "example: " + example, size=13, anchor="start")
X, W = 490, 24
d.text(X, 16, "(b) A derivation of aabbcc", bold=True, size=15, anchor="start")
for k, (form, i, left, right) in enumerate(steps + [(word, 9, "", "")]):
    y = 44 + 44 * k
    d.cells(X, y, form, w=W, h=26, fills={j: PALE["red"] for j in range(i, i + len(left))}, mono=True)
    if left:
        d.text(X + 6 * W + 16, y + 13, f"{left} → {right}", size=13, anchor="start", mono=True)
d.save(__file__)

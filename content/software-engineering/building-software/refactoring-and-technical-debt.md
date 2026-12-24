---
id: software-engineering/building-software/refactoring-and-technical-debt
title: Refactoring and technical debt
summary: Improving the structure of working code in small safe steps, and the cost of not doing it.
prerequisites: [software-engineering/building-software/software-testing, software-engineering/designing-software/design-patterns]
tags: [software-engineering, refactoring, maintenance]
aliases: [rifattorizzazione, debito tecnico, code refactoring]
references:
  - title: "Unit Testing"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/reproducible-research/testing/testing-unittest.md
    license: CC-BY-4.0
    note: Checked that unit tests catch mistakes made while tidying up a working function.
  - title: "Acceptance and Regression Testing"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/reproducible-research/testing/testing-acceptance-regression.md
    license: CC-BY-4.0
    note: Checked how recorded outputs serve as expected outputs, and that they show change and not correctness.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Code that works today must be changed tomorrow, and how hard that is depends on its structure. **Refactoring** changes the structure of a program without changing what it does: names become clearer, duplicated rules are brought together, a long function is split. It is done in steps so small that each can be checked at once. **Technical debt** is a metaphor for the other side: a quick solution saves time now, and until it is improved every later change costs a little extra, like interest on a loan.

## Preserving behaviour

Let $f$ be the old version of a piece of code and $g$ the new one. A refactoring requires $g(x) = f(x)$ for every input $x$ that callers may legitimately use, where the result includes visible effects such as files written and exceptions raised. What counts as visible has to be decided. Callers of a public function see its name, its parameters and its results; they are not supposed to depend on its private helpers. Running time usually changes a little and is normally left out of the definition, but in a program with tight deadlines it belongs in it.

Equality composes, and this is why small steps work. If $f_0, f_1, \dots, f_k$ are successive versions and each step satisfies $f_{i+1} = f_i$, then $f_k = f_0$. A large restructuring can therefore be a chain of steps, each easy to verify. When a check fails after a step of five lines, the mistake is in those five lines; after a rewrite of five thousand, it has to be hunted by [debugging](debugging.md).

By this definition, adding a feature or repairing a defect is not refactoring. Mixing them is unwise, because a changed result could then be either the intended improvement or an accident. One works in alternation: first restructure with behaviour fixed, then change behaviour in the improved structure.

## The safety net

Equality on all inputs can sometimes be proved, and a tool that renames a variable in a statically typed language can check the conditions for it. More often one relies on [tests](software-testing.md) that pass before and after each step. If the code has none, write **characterisation tests** first: run it on a range of inputs, record the outputs, and take them as expected values. These tests do not say that the outputs are right. They say that they are unchanged, which is what a refactoring promises. A strange result discovered in this way is noted and dealt with separately.

## A worked example

A small shop computes the price and the delivery time of a parcel. The figures are invented.

```python
def price(kind, kg):
    if kind == "express":
        return 9 + 2 * kg
    elif kind == "economy":
        return 3 + 1 * kg
    else:
        return 5 + 1 * kg

def days(kind):
    if kind == "express":
        return 1
    elif kind == "economy":
        return 7
    else:
        return 3
```

Both functions repeat the same decision. Adding a new kind means finding every such chain, and forgetting one would silently apply the standard value. First, record the present behaviour:

```python
cases = [(k, kg) for k in ("express", "economy", "standard", "expres") for kg in (0, 1, 5)]
recorded = {(k, kg): (price(k, kg), days(k)) for k, kg in cases}

def changed(new_price, new_days):
    result = []
    for (k, kg), old in recorded.items():
        try:
            new = (new_price(k, kg), new_days(k))
        except Exception as e:
            new = type(e).__name__
        if new != old:
            result.append((k, kg, old, new))
    return result

print(len(recorded), recorded["express", 5], changed(price, days))
```

```output
12 (19, 1) []
```

Now move the facts into one table and let the functions read it.

```python
SERVICES = {          # fixed price, price per kg, days
    "express": (9, 2, 1),
    "economy": (3, 1, 7),
    "standard": (5, 1, 3),
}

def price2(kind, kg):
    fixed, per_kg, _ = SERVICES[kind]
    return fixed + per_kg * kg

def days2(kind):
    return SERVICES[kind][2]

for row in changed(price2, days2):
    print(row)
```

```output
('expres', 0, (5, 3), 'KeyError')
('expres', 1, (6, 3), 'KeyError')
('expres', 5, (10, 3), 'KeyError')
```

Nine of the twelve cases agree. The other three contain a misspelt kind, which the old code treated as standard and the new code rejects. Rejecting it may well be better, but it is a change of behaviour. To finish the refactoring, look the table up with `SERVICES.get(kind, SERVICES["standard"])` in both functions; with that change all twelve cases agree. Whether unknown kinds should be refused is then a separate decision, made with those who call the function. The deliberate inclusion of an odd input is what brought the question to light.

A new kind of service now needs one new line. If services later differed in the form of their calculation and not only in numbers, the table could hold functions, which is the strategy [pattern](../designing-software/design-patterns.md). To introduce it before there is such a need would add structure without a benefit.

## Debt as a calculation

Suppose that a typical change in a tangled module takes $a$ hours, that it would take $b < a$ hours after a refactoring, and that the refactoring costs $R$ hours. After $n$ changes the totals are $an$ without it and $R + bn$ with it. The refactoring has paid for itself when

$$
R + bn \le an, \qquad\text{that is}\qquad n \ge \frac{R}{a - b}.
$$

With invented values $a = 5$, $b = 3$ and $R = 12$, the balance is reached at $n = 12/2 = 6$ changes, when both totals are 30 hours. After 10 changes the comparison is 50 against 42.

![Total hours against the number of changes for the invented figures of the example. Without refactoring the line starts at 0 and climbs by 5 hours per change; with it the line starts at 12 and climbs by 3. They meet at 6 changes and 30 hours, and beyond that point the refactoring saves time.](../../../figures/software-engineering/building-software/refactoring-break-even.svg)

The formula contains its own limiting cases. If the code will not be changed again, $n = 0$ and no cleaning pays, however ugly the code. If $a - b$ is close to zero, the refactoring did not remove the real difficulty. Effort is best spent where poor structure and frequent change coincide, and the history kept by version control shows which files change often.

The numbers are estimates at best, since nobody measures $a$ and $b$ for the same change. The model also assumes that $a$ stays constant. If each hurried change makes the next one harder, $a$ grows with $n$ and the balance comes sooner. The metaphor has limits too: a loan has known terms, whereas the cost of poor structure is uncertain and may never fall due.

Debt can be reasonable. Taking a shortcut to learn whether anyone wants a feature is sensible if the shortcut is recorded and the code may be thrown away. The harmful kind is the debt nobody decided on, which accumulates because each single compromise looked too small to mention.

## Signs and common mistakes

Certain patterns suggest where to look: the same rule in several places, a function that does several jobs, a long list of parameters that always travel together, a change that forces edits in many files. They are hints and not faults. Two pieces of code may look alike today and follow rules that will evolve separately, and merging them would tie together what should stay apart.

The commonest mistake is to call any rewrite a refactoring. A rewrite from nothing discards behaviour that nobody remembered to specify, and there is no working version until the end. Another is to leave a restructuring half finished, so that old and new styles coexist and readers must know both. A third is to change tests and code in the same step, which removes the fixed point against which the change was to be judged; when an interface has to change, keep the old form as a thin wrapper until its callers have moved.

Refactoring depends on tests for safety and on [modularity](../designing-software/modularity-and-abstraction.md) for its aim, and continuous integration makes it practical in a team by merging the small steps before they can conflict.

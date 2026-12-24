---
id: software-engineering/building-software/software-testing
title: Software testing
summary: Finding errors by running a program on chosen inputs, from unit tests to coverage and its limits.
prerequisites: [algorithms-and-data-structures/foundations/loop-invariants-and-correctness, software-engineering/designing-software/modularity-and-abstraction]
tags: [software-engineering, testing]
aliases: [collaudo del software, test del software]
references:
  - title: "General guidance and good practice for testing"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/reproducible-research/testing/testing-guidance.md
    license: CC-BY-4.0
    note: Checked the definition and limits of code coverage, test doubles, and the balance between fast and slow tests.
  - title: "Overview of Testing Types"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/reproducible-research/testing/testing-overview.md
    license: CC-BY-4.0
    note: Checked the meaning of unit, integration, system, acceptance and regression tests.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A test runs a program on an input somebody chose and compares what happens with what should happen. If the two differ, something is wrong: in the program, in the expectation, or in the environment. If they agree, one more behaviour is known to be right, and nothing certain follows about the inputs that were not tried. The craft of testing lies in that gap. There are far too many inputs to run, so a tester picks a few that are likely to reveal the mistakes people really make.

## What a test consists of

A test has three parts: a starting state and input, an action, and an **oracle**, which decides whether the outcome is acceptable. The simplest oracle is a value worked out independently of the program, by hand or from the specification. Copying the program's present output into the test gives a weaker oracle: it detects change, not error, because a wrong answer would be recorded as the expected one.

Write $f$ for the program, $D$ for its set of valid inputs, and $S(x, y)$ for the statement "output $y$ is acceptable for input $x$". The program is correct when $S(x, f(x))$ holds for every $x$ in $D$. A test suite is a finite subset $T$ of $D$, and it passes when $S(x, f(x))$ holds for every $x$ in $T$. One failing input refutes correctness. A passing suite proves it only if $T = D$, or if some further argument shows that the untested inputs behave like the tested ones. Exhaustive testing is seldom possible: a function of two 64-bit integers has $2^{128} \approx 3.4 \times 10^{38}$ inputs. To cover all inputs by reasoning instead, one uses a proof, as in [loop invariants](../../algorithms-and-data-structures/foundations/loop-invariants-and-correctness.md).

## Choosing inputs

Since a suite is a small sample, its members should differ in ways that matter. **Equivalence partitioning** divides the inputs into classes that the specification treats alike and takes at least one from each. **Boundary value analysis** adds the inputs on either side of each border between classes, because writing `>` for `>=` changes the result at the border and nowhere else.

Take an invented rule for shipping. An order below 50 euros pays 5 euros, and an order of 50 or more pays nothing. Members pay 2 euros less, but the fee is never negative. Amounts are whole euros. The rule has two conditions, so there are four classes, and the border lies between 49 and 50. Here is an implementation with a defect:

```python
def shipping(total, member):
    fee = 5
    if total >= 50:
        fee = 0
    if member:
        fee = fee - 2
    return fee

suite = [((20, False), 5), ((20, True), 3), ((80, False), 0)]
for args, expected in suite:
    print(args, shipping(*args) == expected)
```

```output
(20, False) True
(20, True) True
(80, False) True
```

All three tests pass. The missing class, a member with a large order, exposes the defect: `shipping(80, True)` returns $0 - 2 = -2$, where the rule demands 0. The repair is to return `max(0, fee)`. The border needs its own tests: `shipping(49, False)` must be 5 and `shipping(50, False)` must be 0. Without them, an implementation that said `total > 50` would pass the four class tests, since 20 and 80 lie well away from the border.

## Coverage and what it misses

**Coverage** measures how much of the code a suite executes. Statement coverage is the fraction of statements run at least once. Branch coverage is the fraction of branch outcomes taken, counting the true and the false outcome of each decision separately. Full branch coverage implies full statement coverage in ordinary structured code whose statements are all reachable, but not conversely: an `if` without an `else` can have every statement run while its false outcome is never taken.

The three tests above reach 100 per cent of both. Each condition has been true once and false once, yet the function is wrong. The fault depends on a combination of outcomes, that is, on a **path** through the code. The figure shows the four paths.

![The four paths through the shipping function, with the fee after each decision. Three tests follow three of the paths and between them take both outcomes of both decisions, so branch coverage is complete; the fault sits on the fourth path, which ends with a fee of -2.](../../../figures/software-engineering/building-software/shipping-paths.svg)

Path coverage would have found this fault, but it does not scale. A sequence of $k$ independent two-way decisions has $2^k$ paths, so 20 such decisions give 1,048,576, and a loop with no fixed bound gives infinitely many. Even full path coverage can miss an error that shows only for some values along a path, and no measure based on existing code can point to code that was forgotten.

Low coverage is therefore informative and high coverage much less so: a line that never ran has not been tested, while a line that ran may never have been checked. A suite with no assertions at all can reach full coverage. **Mutation testing** asks a sharper question. A tool makes a small change to the program, such as replacing `>=` by `>`, and reruns the suite. If no test fails, the suite cannot tell the two programs apart. In the example, the three tests do not notice that mutant, while the test at 50 does. Some mutants behave exactly like the original, so a perfect score is not always attainable.

## Levels of testing

A **unit test** exercises one function or class by itself. It is fast, and a failure points to a small region of code. What the unit depends on, such as a clock, a network or a database, may be replaced by a **test double** that returns prepared answers. This is easy when the dependency sits behind a small interface, one of the practical rewards of [modularity](../designing-software/modularity-and-abstraction.md).

An **integration test** runs several real parts together, to catch disagreements between them: one module sends metres and the other expects feet, and each passes its own unit tests. A **system test** drives the complete program as a user would, and an **acceptance test** asks whether it meets the needs it was built for. The larger tests are more realistic, but usually slower and less helpful in locating a fault, so many projects keep a large number of unit tests and fewer of the rest.

A **regression test** is defined by its purpose. It is run again after changes to detect that something which worked has stopped working. When a defect is repaired, the input that revealed it should become such a test; it ought to fail before the repair and pass after it.

## Limits

Could some cleverer method find a finite suite that settles correctness for any program? Suppose a testing tool could decide, for every program and input, whether the program ever returns 0. It would then solve the [halting problem](../../theory-of-computation/computability/halting-problem.md): given a program, write another that runs it, ignores its result and then returns 0, and ask the tool about that one. So no general procedure exists, though for particular programs and small finite domains the question can be settled.

A more ordinary limit is the oracle. For a weather simulation nobody knows the right answer in advance, and one falls back on properties, special cases with known solutions, or comparison with another program. Programs whose results depend on the interleaving of threads add a further one, because a test that passes today may fail tomorrow on the same input.

## Common mistakes

Computing the expected value with the same formula as the code repeats its mistakes. Tests that depend on the order in which they run, or on data left by another test, fail for reasons unrelated to the code. Tests of internal details break whenever the code is reorganised, even if its behaviour is unchanged, and discourage improvement. Finally, invalid inputs deserve tests as well: a function that promises to reject a negative total should be checked for doing so.

Later pages build on this one. Property-based testing lets a machine choose the inputs, debugging starts from a failing test, refactoring relies on passing ones, and continuous integration runs the suite on every change.

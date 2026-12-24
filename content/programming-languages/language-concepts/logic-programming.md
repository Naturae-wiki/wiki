---
id: programming-languages/language-concepts/logic-programming
title: Logic programming
summary: Programs as facts and rules, run by unification and search.
prerequisites: [discrete-mathematics/logic-and-proof/predicate-logic, programming-languages/language-concepts/type-inference, algorithms-and-data-structures/design-techniques/backtracking-and-branch-and-bound]
tags: [programming-languages, logic, unification]
aliases: [programmazione logica, Prolog]
references:
  - title: "Structure and Interpretation of Computer Programs, section 4.4"
    author: Abelson, Sussman, Sussman
    url: https://github.com/sarabander/sicp/blob/master/html/4_002e4.xhtml
    license: CC-BY-SA-4.0
    note: Checked unification, the rejection of a variable bound to a term containing it, infinite loops, and negation under the closed world assumption.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most programs say how to compute an answer. A logic program says what is true, as a collection of facts and rules, and is then asked a question. The system looks for a proof of the question from the program, and the values it has to choose for the variables along the way are the answer. Two mechanisms do all the work. Unification finds out whether a rule can apply to a question and with which values. Search tries the applicable rules, going back when a choice leads nowhere.

## Facts, rules and queries

In the notation of Prolog, the best-known logic language, names starting with a capital letter (or an underscore) are variables, and names starting with a small letter stand for constants, functions and relations:

```text
parent(ada, bruno).
parent(ada, carla).
parent(carla, dario).

ancestor(X, Y) :- parent(X, Y).
ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).
```

The first three lines are facts. The other two are rules: read `:-` as "if" and the comma as "and". Each line, called a clause, stands for a formula of [predicate logic](../../discrete-mathematics/logic-and-proof/predicate-logic.md) whose variables are universally quantified. The last one is

$$
\forall X\, \forall Y\, \forall Z\; \bigl(\mathrm{parent}(X, Z) \land \mathrm{ancestor}(Z, Y) \rightarrow \mathrm{ancestor}(X, Y)\bigr).
$$

Clauses of this form, with one conclusion and a conjunction of zero or more positive conditions, are called definite clauses. A query such as `ancestor(ada, W)` asks for values of $W$ that make the statement a logical consequence of the program.

The same relation serves several questions. `ancestor(ada, W)` asks for descendants of Ada, `ancestor(W, dario)` for ancestors of Dario, and `ancestor(bruno, dario)` for a yes or no. A function would have fixed which argument is the input.

## Unification

A term is a variable, a constant, or a function symbol applied to terms, such as $f(X, g(a))$. A substitution assigns terms to variables. To unify two terms is to find a substitution that makes them identical. The algorithm is the one used for type equations in [type inference](type-inference.md); work through the terms from the outside in, and at each pair, after replacing the variables that already have values:

- if the two are the same variable or the same constant, there is nothing to do;
- if one is a variable $X$ and the other a term $t$ that does not contain $X$, set $X = t$;
- if both have the same function symbol and the same number of arguments, unify the arguments in pairs;
- otherwise, fail.

As an example, unify $f(X, g(Y))$ with $f(g(Z), X)$. The outer symbols agree. The first arguments give $X = g(Z)$. The second arguments are $g(Y)$ and $X$, that is $g(Z)$, so $Y = Z$. Both terms become $f(g(Z), g(Z))$. Nothing is said about $Z$, because nothing needs to be. The algorithm yields a most general unifier: any other unifier is obtained from it by further substitution, for instance $Z = a$. It makes no commitment that a later step might regret.

The condition that $X$ must not occur in $t$ is the occurs check. The equation $X = f(X)$ has no solution among finite terms, since the right side always has one more symbol than the left. Many Prolog systems skip this check by default for speed, and there such an equation can succeed and create a cyclic term.

## Answering a query by search

A query is a list of goals. To solve it, take the first goal and find a clause whose conclusion unifies with it, after giving the clause's variables fresh names so that they do not clash with those in use. Replace the goal by the clause's conditions, apply the substitution to the whole list, and continue. When the list is empty, the query has been proved. If no clause fits, return to the last choice and try the next clause.

This is [backtracking](../../algorithms-and-data-structures/design-techniques/backtracking-and-branch-and-bound.md) over a tree whose nodes are goal lists. Prolog explores it depth first, with clauses in the order written and goals from left to right.

![The search tree for the query ancestor(ada, W). Each branch is one choice of clause for the first goal; “solved” leaves give the answers bruno, carla and dario in this order, and the dashed leaves are goals that match no fact.](../../../figures/programming-languages/language-concepts/ancestor-search-tree.svg)

Follow it for `ancestor(ada, W)`. The first rule turns the goal into `parent(ada, W)`, which unifies with two facts and gives $W$ = bruno, then $W$ = carla. The second rule gives `parent(ada, Z), ancestor(Z, W)`. With $Z$ = bruno the remaining goal `ancestor(bruno, W)` fails under both rules, because Bruno has no recorded children. With $Z$ = carla, the first rule yields $W$ = dario, and the second leads to `ancestor(dario, W)`, which fails. The answers are bruno, carla, dario.

## A small interpreter

The whole mechanism fits in a page. Variables are strings starting with a capital letter (fresh copies get a number), compound terms are tuples, and `s` is the substitution as a dictionary.

```python
from itertools import count

def is_var(t): return isinstance(t, str) and t[0].isupper()

def walk(t, s):
    while is_var(t) and t in s: t = s[t]
    return t

def occurs(x, t, s):
    t = walk(t, s)
    return t == x or isinstance(t, tuple) and any(occurs(x, u, s) for u in t)

def unify(a, b, s):
    a, b = walk(a, s), walk(b, s)
    if a == b: return s
    if is_var(a): return None if occurs(a, b, s) else {**s, a: b}
    if is_var(b): return unify(b, a, s)
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b):
        for x, y in zip(a, b):
            s = unify(x, y, s)
            if s is None: return None
        return s
    return None

print(unify(("f", "X", ("g", "Y")), ("f", ("g", "Z"), "X"), {}))
print(unify("X", ("f", "X"), {}))
```

```output
{'X': ('g', 'Z'), 'Y': 'Z'}
None
```

The solver is a generator that yields one substitution for each proof. Backtracking is simply the `for` loop going on to the next clause, with the old `s` still intact because `unify` never modifies it.

```python
fresh = count(1)

def rename(t, n):
    if isinstance(t, tuple): return tuple(rename(u, n) for u in t)
    return f"{t}{n}" if is_var(t) else t

def solve(goals, s, program):
    if not goals:
        yield s
        return
    for clause in program:
        head, *body = rename(clause, next(fresh))
        s2 = unify(goals[0], head, s)
        if s2 is not None:
            yield from solve(body + goals[1:], s2, program)

program = [(("parent", "ada", "bruno"),), (("parent", "ada", "carla"),),
           (("parent", "carla", "dario"),),
           (("ancestor", "X", "Y"), ("parent", "X", "Y")),
           (("ancestor", "X", "Y"), ("parent", "X", "Z"), ("ancestor", "Z", "Y"))]
print([walk("W", s) for s in solve([("ancestor", "ada", "W")], {}, program)])
print([walk("W", s) for s in solve([("ancestor", "W", "dario")], {}, program)])
```

```output
['bruno', 'carla', 'dario']
['carla', 'ada']
```

## What the search guarantees

Every answer found is correct: each step replaces a goal by conditions that imply it, so an empty list means that the original query follows from the program. This is soundness, and it relies on the occurs check.

In the other direction, if an instance of the query follows from a program of definite clauses, then the tree contains a successful branch that yields it or something more general. This is the completeness theorem for this kind of search, stated here without proof. Depth-first search may nevertheless miss it by disappearing into an infinite branch. Suppose the second rule were written `ancestor(X, Y) :- ancestor(X, Z), parent(Z, Y)`. Logically it defines the same relation. But after the three answers the search keeps replacing an `ancestor` goal by another `ancestor` goal, and never stops. If this rule were also placed first, not a single answer would appear. Breadth-first search would find every answer after finite time, though it might still run on afterwards, and it needs much more memory.

So a logic program has two readings. The declarative reading, as formulas, does not depend on the order of clauses and goals. The procedural reading does. Restricted languages narrow the gap: Datalog, without compound terms, has finitely many possible facts for a given program, and can be evaluated by adding facts until nothing new appears, which always ends.

## Negation as failure

Prolog offers a negation that means "cannot be proved": `\+ parent(bruno, X)` succeeds because the search for a child of Bruno fails after finitely many steps. That agrees with logical negation only if the program is complete about the matter, the closed world assumption. The absence of a fact would otherwise mean no more than "unknown". The order of goals matters here as well. A negated goal should be reached when its variables already have values, because it only tests and never supplies values.

## Common mistakes

The sign `=` in Prolog means unification, not arithmetic: `X = 1 + 2` binds `X` to the term $1 + 2$, and the evaluated version is `X is 1 + 2`. An arithmetic goal of this kind works in one direction only, since the right side must be known, so relations that use it are not automatically reversible.

Beginners also expect one answer where the system gives one for each proof. If Dario could be reached from Ada along two lines of descent, he would be listed twice.

## Connections

Logic programming is one of the styles compared in [programming paradigms](programming-paradigms.md). Database queries share its declarative reading, and recursive queries in SQL compute relations like `ancestor`. The search for a proof is also the starting point for reading programs as proofs, in [propositions as types](propositions-as-types.md), where the proof itself is what gets run.

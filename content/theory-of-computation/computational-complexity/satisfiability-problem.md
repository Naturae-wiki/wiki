---
id: theory-of-computation/computational-complexity/satisfiability-problem
title: Satisfiability problem
summary: Deciding whether a logical formula can be made true, the first NP-complete problem, and how solvers attack it.
prerequisites: [theory-of-computation/computational-complexity/np-completeness, algorithms-and-data-structures/design-techniques/backtracking-and-branch-and-bound]
tags: [complexity-theory, logic, search]
aliases: [SAT, problema della soddisfacibilità booleana, soddisfacibilità proposizionale]
references:
  - title: "2-SAT"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/2SAT.md
    license: CC-BY-SA-4.0
    note: Checked the definition of SAT in conjunctive normal form, its NP-completeness, and that 2-SAT is solvable in linear time through implications.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A formula of propositional logic is a list of demands on some yes or no variables: this or that must hold, these two cannot hold together. The satisfiability problem, SAT for short, asks whether all the demands can be met at once. Checking a proposed set of values takes one pass through the formula, while $n$ variables have $2^n$ possible sets of values. SAT was the first problem proved [NP-complete](np-completeness.md), so nobody knows a method that is fast on every formula. Yet programs called SAT solvers settle many formulas from practice with thousands of variables.

## The problem and its standard form

A **literal** is a variable $x$ or its negation $\lnot x$. A **clause** is a disjunction of literals, such as $x \lor \lnot y \lor z$. A formula is in **conjunctive normal form** (CNF) if it is a conjunction of clauses. An assignment gives each variable the value true or false; it satisfies a clause if it makes at least one of its literals true, and it satisfies the formula if it satisfies every clause. The empty clause has no literal that could be true, so no assignment satisfies it.

**SAT.** Given a formula in CNF, is there an assignment that satisfies it?

If the clauses have at most $k$ literals each, the problem is called $k$-SAT. By the Cook-Levin theorem, proved on the page about NP-completeness, SAT is NP-complete. It stays so with three literals per clause, for the following reason. A longer clause can be cut with a new variable $y$: replace

$$
\ell_1 \lor \ell_2 \lor \dots \lor \ell_k \quad\text{by}\quad (\ell_1 \lor \ell_2 \lor y) \land (\lnot y \lor \ell_3 \lor \dots \lor \ell_k) .
$$

If the long clause is true, some $\ell_i$ is true. Set $y$ false if $i \le 2$ and true otherwise, and both new clauses hold. Conversely, whichever value $y$ has, one of the new clauses must be satisfied by some $\ell_i$, so the long clause holds. Each cut removes one literal from the long clause, and after $k - 3$ cuts no clause has more than three.

## Turning any formula into clauses

Problems rarely arrive in CNF. The distributive law can always produce it, at a price: expanding $(x_1 \land y_1) \lor \dots \lor (x_n \land y_n)$ gives one clause for each way of picking a letter from every pair, which is $2^n$ clauses.

The remedy is to name the parts of the formula. Introduce a variable $z_i$ for $x_i \land y_i$, and express $z_i \leftrightarrow (x_i \land y_i)$ with three clauses:

$$
(\lnot z_i \lor x_i) \land (\lnot z_i \lor y_i) \land (z_i \lor \lnot x_i \lor \lnot y_i) .
$$

Then add the clause $z_1 \lor \dots \lor z_n$. The total is $3n + 1$ clauses instead of $2^n$; for $n = 20$, 61 instead of 1,048,576. The new formula is not equivalent to the old one, since it speaks of more variables, but it is satisfiable exactly when the old one is: any satisfying assignment of the $x_i$ and $y_i$ extends to the $z_i$ by computing them, and dropping the $z_i$ gives back a solution. With connectives of two arguments, naming every part of a formula in this way multiplies its size by a constant at most.

## Unit propagation and branching

Trying all assignments ignores what the clauses say. Suppose some variables have been given values. A clause with a true literal is satisfied and can be dropped. In the others, false literals can be deleted. If a clause is left with a single literal, that literal is forced to be true. This is **unit propagation**, and one forced value often forces the next. If a clause becomes empty, the current choices are contradictory.

The procedure known as DPLL, after Davis, Putnam, Logemann and Loveland, is [backtracking](../../algorithms-and-data-structures/design-techniques/backtracking-and-branch-and-bound.md) with this rule. Propagate as far as possible. If a clause is empty, go back; if no clause is left, a solution has been found; otherwise choose a variable, try one value, and if that fails try the other. It gives the right answer because propagation discards no solution that is compatible with the choices made, and the two branches cover both values.

Take six clauses on four variables:

$$
(a \lor b),\ (a \lor \lnot b \lor c),\ (a \lor \lnot c \lor d),\ (\lnot b \lor \lnot d),\ (\lnot a \lor c \lor d),\ (\lnot a \lor \lnot c) .
$$

No clause has a single literal, so we must choose. Try $a$ false. The first clause forces $b$, then the second forces $c$, then the third forces $d$, and now the fourth, $\lnot b \lor \lnot d$, is violated. So $a$ must be true. The last clause forces $c$ false, the fifth forces $d$ true, and the fourth forces $b$ false. Every clause is satisfied. One choice was enough where a blind search could try up to 16 assignments, and the solution found is the only one.

![Search tree for the six clauses. The left branch, a false, forces three values in turn, each by the clause written beside the arrow, and ends in a violated clause. The right branch, a true, forces the other three values and satisfies everything.](../../../figures/theory-of-computation/computational-complexity/sat-propagation.svg)

In the program a literal is a nonzero integer: 1 stands for $a$ and $-1$ for $\lnot a$.

```python
def simplify(clauses, lit):
    """Make lit true: drop satisfied clauses, delete the false literal elsewhere."""
    return [c - {-lit} for c in clauses if lit not in c]

dead_ends = 0

def dpll(clauses, chosen=()):
    global dead_ends
    while unit := next((c for c in clauses if len(c) == 1), None):
        (lit,) = unit
        clauses, chosen = simplify(clauses, lit), chosen + (lit,)
    if frozenset() in clauses:
        dead_ends += 1
        return None
    if not clauses:
        return chosen
    v = min(abs(l) for c in clauses for l in c)
    for lit in (-v, v):
        found = dpll(simplify(clauses, lit), chosen + (lit,))
        if found is not None:
            return found
    return None

example = [{1, 2}, {1, -2, 3}, {1, -3, 4}, {-2, -4}, {-1, 3, 4}, {-1, -3}]
print(dpll([frozenset(c) for c in example]), dead_ends)
```

```output
(1, -3, 4, -2) 1
```

Variables that no longer occur in any clause are absent from the answer and may take either value.

## Learning from a conflict

Look again at why $a$ false failed. The violated clause was $\lnot b \lor \lnot d$, and $d$ had been forced by $a \lor \lnot c \lor d$. An assignment that satisfies both clauses satisfies $a \lor \lnot b \lor \lnot c$ too: if $d$ is true, then $\lnot b$ must hold, and if $d$ is false, then $a \lor \lnot c$ must. Combining two clauses in this way, by cancelling a variable that occurs with opposite signs, is called **resolution**. Continue backwards. Resolving with $a \lor \lnot b \lor c$ gives $a \lor \lnot b$, and resolving with $a \lor b$ gives the clause $a$ alone.

The clause just derived follows from the formula, whatever other choices were in force. Suppose the solver had first guessed values for ten unrelated variables. Plain backtracking could meet the same contradiction again under each combination of those guesses. A solver that adds the learned clause $a$ to the formula meets it once. It can also jump straight back past the irrelevant guesses. This is **conflict-driven clause learning**, the basis of most modern complete solvers, combined with careful data structures for propagation, heuristics that prefer variables seen in recent conflicts, and restarts.

## Formulas that are hard to refute

When a formula is satisfiable, a solver can show the assignment. When it is not, the whole tree must be closed. Consider the claim that $h + 1$ pigeons fit into $h$ holes with at most one in each. Let $x_{pk}$ mean that pigeon $p$ sits in hole $k$: every pigeon gives a clause saying that it sits somewhere, and every hole forbids each pair of pigeons. We know at once that this is impossible. The program does not see the counting argument.

```python
def pigeons(h):
    x = lambda p, k: p * h + k + 1
    somewhere = [frozenset(x(p, k) for k in range(h)) for p in range(h + 1)]
    apart = [frozenset({-x(p, k), -x(q, k)})
             for k in range(h) for p in range(h + 1) for q in range(p)]
    return somewhere + apart

for h in range(2, 7):
    dead_ends = 0
    formula = pigeons(h)
    print(h, h * (h + 1), len(formula), dpll(formula), dead_ends)
```

```output
2 6 9 None 2
3 12 22 None 9
4 20 45 None 52
5 30 81 None 375
6 42 133 None 3246
```

The columns are holes, variables, clauses, answer and dead ends. From five holes to six the dead ends grow almost ninefold, for 12 more variables. This is not a defect of our crude choice of variables: every resolution proof that the pigeonhole formula is unsatisfiable has exponential length, a theorem of Haken from 1985 that we quote without proof. A run of DPLL, or of clause learning on the original variables, that ends with "unsatisfiable" contains such a proof, so these methods cannot be fast here.

## Easy special cases

If every clause has at most two literals, the problem is in $\mathrm P$, and propagation shows why. Propagate any one-literal clauses first; a conflict at this stage means that the formula is unsatisfiable. Then choose a literal, make it true and propagate. Each two-literal clause is now either satisfied, or untouched, because a clause that lost one literal became a unit and was then satisfied. If no conflict appeared, the remaining clauses are therefore a subset of the original ones. They are satisfiable if the original formula was, so the choice never has to be revised. If a conflict appeared, take the opposite value; if that fails as well, the formula is unsatisfiable. Each variable is tried at most twice, so the total time is polynomial. A graph method based on strongly connected components does it in linear time. With three literals the argument breaks, since a clause can be left with two literals and is then a new constraint.

Another easy case is that of Horn clauses, with at most one positive literal each. Propagate the units from the original formula. If no clause becomes empty, set all the remaining variables to false: every remaining clause has at least two literals, one of them negative, so it is satisfied.

## Common mistakes

- **Reading "NP-complete" as "hopeless in practice".** The theorem concerns the worst case. Number of variables alone says little: a structured formula with many thousands of variables may be easy and a pigeonhole formula with a few hundred may not.
- **Confusing satisfiable with valid.** A formula is valid if every assignment makes it true. $F$ is valid exactly when $\lnot F$ is unsatisfiable, which is how solvers are used to prove statements.
- **Testing a disjunction of conjunctions and expecting difficulty.** In that form satisfiability is trivial: look for one term without a variable and its negation. The hard part is hidden in the conversion.

## Where this leads

SAT matters in two directions. In theory it is the usual starting point for proving that other problems are NP-complete. In practice the reductions run the other way: a timetable, a circuit check or a puzzle is translated into clauses and handed to a solver. If the variables are bound alternately by "for all" and "there exists", the question becomes harder still, as far as is known, and leads to [polynomial space](polynomial-space.md).

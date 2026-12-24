---
id: theory-of-computation/computational-complexity/np-completeness
title: NP-completeness
summary: The hardest problems in NP, the Cook-Levin theorem and polynomial reductions between problems.
prerequisites: [theory-of-computation/computational-complexity/p-and-np, discrete-mathematics/logic-and-proof/propositional-logic, theory-of-computation/computability/reductions-and-undecidability]
tags: [complexity-theory, np-completeness, reductions]
aliases: [NP-completezza, problemi NP-completi, teorema di Cook-Levin]
references:
  - title: "Open Logic Text: Reducibility"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/computability/computability-theory/reducibility.tex
    license: CC-BY-4.0
    note: Checked the definition of NP-complete through many-one reductions computed in polynomial time.
  - title: "2-SAT"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/2SAT.md
    license: CC-BY-SA-4.0
    note: Checked that satisfiability is NP-complete, while clauses of two literals can be handled in linear time.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

For thousands of problems about schedules, graphs, circuits and packings, a solution is quick to check, but nobody knows a fast way to find one. A great many of them turn out to be the same problem in different clothes: a fast algorithm for any one could be converted into a fast algorithm for all the others, and for everything else in NP. These problems are called NP-complete. The conversions are the [reductions](../computability/reductions-and-undecidability.md) of computability theory with a time limit added.

## Polynomial reductions

Let $A$ and $B$ be languages. A **polynomial reduction** of $A$ to $B$ is a function $f$, computed in polynomial time, such that $x \in A$ if and only if $f(x) \in B$ for every string $x$. We write $A \le_p B$.

**Lemma.** If $A \le_p B$ and $B \in \mathrm P$, then $A \in \mathrm P$.

*Proof.* On input $x$ of length $n$, compute $f(x)$ in time at most $cn^k$ (for $n \ge 1$), and run the algorithm for $B$ on it. A machine writes at most one symbol per step, so $f(x)$ has length at most $n + cn^k$. If the algorithm for $B$ takes time $O(m^j)$ on inputs of length $m \ge 1$, the total is $O(n^{kj})$, which is polynomial. $\blacksquare$

The same bound on the length shows that polynomial reductions can be composed.

A language $B$ is **NP-hard** if $A \le_p B$ for *every* $A$ in [NP](p-and-np.md). It is **NP-complete** if it is NP-hard and also belongs to NP. By the lemma, if one NP-complete problem is in $\mathrm P$, then $\mathrm P = \mathrm{NP}$. If $\mathrm P \ne \mathrm{NP}$, none of them is.

The definition asks for infinitely many reductions, one for each language in NP, and it is not obvious that any problem meets it. After the first has been found, however, the others are much easier: if $B$ is NP-hard and $B \le_p C$, then $C$ is NP-hard, by composition.

## The Cook-Levin theorem

A *literal* is a variable or its negation, a *clause* is a disjunction of literals, and a formula in conjunctive normal form is a conjunction of clauses. $\mathrm{SAT}$ is the set of such formulas that some assignment of [truth values](../../discrete-mathematics/logic-and-proof/propositional-logic.md) makes true.

**Theorem.** $\mathrm{SAT}$ is NP-complete.

*Proof.* It is in NP: the assignment is the certificate, and evaluating the formula is quick. Now let $A$ be any language in NP, with a verifier $V$. We may take $V$ to be a Turing machine with one tape that receives $x\#c$, where $c$ is a certificate of length at most $p(n)$, and stops within $T$ steps, with $T$ polynomial in $n = |x|$ and at least the length of $x\#c$. Given $x$, we write a formula that says "some $c$ makes $V$ accept".

Picture the run as a table. Row $t$ is the tape after $t$ steps, for $t = 0, \dots, T$, and the columns are the cells within distance $T$ of the start, which the head cannot leave. Each entry is a tape symbol, or a pair (state, symbol) at the position of the head. There are finitely many possible entries, say $K$, a number that depends on $V$ and not on $x$. For each cell $(t, i)$ and each entry $\sigma$ take a variable $y_{t,i,\sigma}$, meaning "cell $i$ holds $\sigma$ in row $t$". The clauses state the following.

1. *Each cell holds exactly one entry*: at least one of its $K$ variables is true, and no two are.
2. *The first row is a start*: the start state is on the first symbol, $x\#$ is in place, and the next $p(n)$ cells hold letters or blanks, with no letter after a blank. The other cells are blank. The letters are left open: they are the certificate.
3. *Each row follows from the previous one.* The head moves one cell at a time, so entry $(t+1, i)$ is determined by the entries $i-1$, $i$, $i+1$ of row $t$. For every triple $(\sigma_1, \sigma_2, \sigma_3)$ with result $\sigma$, add the clause "not $\sigma_1$ at $i-1$, or not $\sigma_2$ at $i$, or not $\sigma_3$ at $i+1$, or $\sigma$ at $i$ in the next row". That makes $K^3$ clauses for each cell. Cells beyond the edge count as blank, and a halted configuration is repeated unchanged.
4. *The run accepts*: some entry in the last row contains the accepting state.

If $V$ accepts $x\#c$ for some $c$, filling in the table of that run satisfies everything. Conversely, a satisfying assignment describes, row by row, a true run on some certificate that ends in acceptance. The table has $(T+1)(2T+1)$ cells, and the number of clauses is at most a constant times $T^2$. So the formula can be written in polynomial time. $\blacksquare$

The proof works for all of NP at once because computation is *local*: each step can be checked by looking at a few neighbouring cells.

## Three literals are enough

$\mathrm{3SAT}$ is the same problem with exactly three literals in each clause, repetitions allowed. Replace a long clause $(\ell_1 \lor \ell_2 \lor \dots \lor \ell_k)$, $k \ge 4$, by

$$
(\ell_1 \lor \ell_2 \lor u_1) \land (\lnot u_1 \lor \ell_3 \lor u_2) \land \dots \land (\lnot u_{k-3} \lor \ell_{k-1} \lor \ell_k)
$$

with new variables $u_1, \dots, u_{k-3}$. If some $\ell_j$ is true, make true the $u$'s that appear without negation in the clauses before the one containing $\ell_j$, and the others false: every new clause holds. If all $\ell_j$ are false, the first clause forces $u_1$, the next one $u_2$, and so on up to $u_{k-3}$, and the last clause fails. A clause with one or two literals is filled up by repeating a literal. So $\mathrm{SAT} \le_p \mathrm{3SAT}$, and $\mathrm{3SAT}$ is NP-complete.

## Worked example: from formulas to graphs

An **independent set** in a graph is a set of vertices no two of which are joined. The problem: given a graph and a number $k$, is there an independent set with $k$ vertices? It is in NP, since the set itself is the certificate.

*Reduction from 3SAT.* For each clause draw a triangle whose vertices are its literals. Join also every two vertices in different triangles that carry opposite literals, $v$ and $\lnot v$. Let $k$ be the number of clauses.

*A satisfying assignment gives an independent set*: pick one true literal in each clause. Two picks are in different triangles and cannot be opposite. *An independent set of size $k$ gives an assignment*: it has at most one vertex in each triangle, hence exactly one. Make these literals true, which never conflicts because opposite literals are joined, and give the remaining variables any value. Each clause has a true literal.

Take $(x \lor y \lor z) \land (\lnot x \lor \lnot y \lor z) \land (\lnot x \lor y \lor \lnot z)$. The graph has 9 vertices, 9 edges in triangles and 6 between opposite literals. The set in the figure picks $y$, $z$ and $y$. So $y$ and $z$ are true, $x$ is free, and all three clauses hold.

![The graph built from the formula with three clauses. Solid edges form one triangle for each clause and dashed edges join opposite literals. The three shaded vertices with a thick rim, y, z and y, are independent, and making y and z true satisfies the formula.](../../../figures/theory-of-computation/computational-complexity/sat-to-independent-set.svg)

The program counts both kinds of solution by exhaustive search, writing `-1` for $\lnot x$, and so on.

```python
from itertools import combinations, product

def to_graph(clauses):
    V = [(i, j) for i, c in enumerate(clauses) for j in range(3)]
    lit = lambda v: clauses[v[0]][v[1]]
    E = {(u, v) for u, v in combinations(V, 2)
         if u[0] == v[0] or lit(u) == -lit(v)}
    return V, E

def independent_sets(V, E, k):
    return sum(not any(p in E for p in combinations(s, 2)) for s in combinations(V, k))

def assignments(clauses, n):
    return sum(all(any((l > 0) == a[abs(l) - 1] for l in c) for c in clauses)
               for a in product([True, False], repeat=n))

yes = [(1, 2, 3), (-1, -2, 3), (-1, 2, -3)]
no = [(1, 1, 1), (-1, 2, 2), (-1, -2, -2)]
for clauses, n in [(yes, 3), (no, 2)]:
    V, E = to_graph(clauses)
    print(len(V), len(E), independent_sets(V, E, len(clauses)), assignments(clauses, n))
```

```output
9 15 12 5
9 19 0 0
```

The columns are vertices, edges, independent sets of size $k$ and satisfying assignments. The last two need not be equal, but one is zero exactly when the other is.

One more step is almost free. A set of vertices is independent exactly when the vertices *outside* it touch every edge, that is, form a **vertex cover**. A graph with $n$ vertices has an independent set of size $k$ if and only if it has a vertex cover of size $n - k$, so vertex cover is NP-complete too.

## Near neighbours

Small changes in a problem can move it across the border. With two literals per clause, satisfiability is solved in linear time. Colouring a graph with three colours is NP-complete and with two is easy. A closed walk through every edge once is easy to find, and a [cycle through every vertex once](../../discrete-mathematics/graph-theory/eulerian-and-hamiltonian-paths.md) is NP-complete. The way to show that a new problem is NP-complete has two parts: exhibit a certificate that can be checked quickly, and reduce a problem *already known* to be NP-complete *to* the new one.

## Common mistakes

**Reducing in the wrong direction.** Translating your problem into SAT shows that SAT solvers can attack it, not that it is hard. Every problem in NP can be translated in this way, the easy ones included.

**Confusing NP-hard with NP-complete.** An NP-hard problem need not be in NP. The halting problem is NP-hard: map $x$ to a machine that tries all certificates of $x$ and stops if one is accepted, and otherwise loops. It is undecidable, so it is not in NP.

**Hiding an exponential in the reduction.** Multiplying out a formula into conjunctive normal form may make it exponentially longer. New variables, as in the step to three literals, are the usual way round.

**Concluding that exponential time has been proved necessary.** This would imply $\mathrm P \ne \mathrm{NP}$, which is open. Nor does the label say that every instance is hard: it concerns the worst case.

## Where this leads

A proof of NP-completeness tells us that a polynomial algorithm would settle the largest open question of the field, and that it is time to change the goal. One can search exhaustively with good pruning, as modern satisfiability solvers do, exploit special structure, or accept a solution within a guaranteed factor of the best, the subject of [approximation algorithms](../../algorithms-and-data-structures/design-techniques/approximation-algorithms.md).

---
id: theory-of-computation/computational-complexity/polynomial-space
title: Polynomial space
summary: Problems solvable with polynomial memory, quantified formulas and games, and Savitch's theorem.
prerequisites: [theory-of-computation/computational-complexity/np-completeness]
tags: [complexity-theory, complexity-classes, space-complexity]
aliases: [PSPACE, spazio polinomiale, teorema di Savitch]
references:
  - title: "Operating Systems and Middleware: processes and protection, end-of-chapter notes"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/processes.tex
    license: CC-BY-SA-3.0
    note: Checked the definitions of PSPACE and PSPACE-complete, and that a fast algorithm for one complete problem would give one for all.
  - title: "Games on arbitrary graphs"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/game_theory/games_on_graphs.md
    license: CC-BY-SA-4.0
    note: Checked the rules for winning and losing positions under optimal play, and the linear time on an explicitly given graph.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Time passes and is gone, but memory can be wiped and used again. A program with a few hundred bits of storage can run through more steps than there are atoms in the Earth, reusing the same cells all along. So a limit on memory is a much more generous limit than the same limit on time. The problems that can be solved with an amount of memory polynomial in the input length form the class PSPACE. It contains NP, and its typical members are questions about alternation: is there a move for me such that for every reply of yours there is a move for me, and so on until I win?

## The class and its hardest problems

$\mathrm{PSPACE}$ is the class of languages decided by a deterministic Turing machine that visits $O(n^k)$ work cells on inputs of length $n$, for some constant $k$. The time is not limited in the definition, but a halting machine cannot repeat a configuration, and with polynomially many cells there are at most $2^{O(n^k)}$ configurations. The page on [P and NP](p-and-np.md) derived from this and from an exhaustive search for certificates the chain

$$
\mathrm P \subseteq \mathrm{NP} \subseteq \mathrm{PSPACE} \subseteq \mathrm{EXP} .
$$

A deterministic machine can swap its two answers, so the complement of a language in $\mathrm{PSPACE}$ is in $\mathrm{PSPACE}$. Therefore $\mathrm{coNP}$ is contained in it as well.

A language is **PSPACE-complete** if it is in $\mathrm{PSPACE}$ and every language in $\mathrm{PSPACE}$ reduces to it in polynomial time. The reductions are those used for [NP-completeness](np-completeness.md). They must be limited in time, not just in space: a reduction with polynomial space could solve the problem by itself. If a PSPACE-complete problem were in $\mathrm P$, then $\mathrm P = \mathrm{PSPACE}$ and also $\mathrm P = \mathrm{NP}$.

## Quantified formulas

A **quantified Boolean formula** binds every variable of a propositional formula with "for all" or "there exists":

$$
Q_1 x_1\, Q_2 x_2 \cdots Q_n x_n\; \varphi(x_1, \dots, x_n), \qquad Q_i \in \{\forall, \exists\} .
$$

Each variable ranges over true (1) and false (0). With no free variables left, the whole is simply true or false. The language TQBF contains the true ones. The satisfiability problem is the special case in which every quantifier is $\exists$.

Take the example

$$
\exists x\, \forall y\, \exists z\; (x \lor y) \land (\lnot y \lor z) \land (\lnot x \lor y \lor \lnot z) .
$$

If $x = 0$, then $y = 0$ violates the first clause, whatever $z$ is. So try $x = 1$. For $y = 0$ the third clause demands $z = 0$, which satisfies the others. For $y = 1$ the second demands $z = 1$, and again all three hold. The formula is true: choose $x = 1$, and then let $z$ copy $y$.

The order of the quantifiers matters. In $\exists x\, \exists z\, \forall y\; \varphi$ the value of $z$ must be fixed before $y$ is known. With $x = 1$, the value $z = 0$ fails for $y = 1$ and $z = 1$ fails for $y = 0$, so this formula is false.

## Evaluating with little memory

To evaluate a quantified formula, try both values of the first variable, evaluate the rest recursively in each case, and combine the two results: with "or" for $\exists$, with "and" for $\forall$.

```python
def evaluate(quantifiers, phi, values=()):
    if len(values) == len(quantifiers):
        return phi(*values)
    results = (evaluate(quantifiers, phi, values + (v,)) for v in (False, True))
    return any(results) if quantifiers[len(values)] == "E" else all(results)

phi = lambda x, y, z: (x or y) and (not y or z) and (not x or y or not z)
swapped = lambda x, z, y: phi(x, y, z)
print(evaluate("EAE", phi), evaluate("EEA", swapped))
```

```output
True False
```

The tree of calls has up to $2^n$ leaves, so the time is exponential. The memory is another matter. When the second half of a call begins, the first half has finished and left one bit behind. At any moment the memory holds one path of the tree: the values chosen so far and one partial result for each level, plus the work for evaluating $\varphi$ once. That is polynomial in the length of the formula, so TQBF is in $\mathrm{PSPACE}$.

![The evaluation tree of the example, with the value of the formula at each leaf and the combined value at each inner node. The thick path is what the recursion remembers while it works on one leaf: four nodes, although the tree has fifteen.](../../../figures/theory-of-computation/computational-complexity/quantifier-tree.svg)

## Why every problem in PSPACE reduces to TQBF

Let $M$ decide a language using at most $s$ cells, with $s$ polynomial in $n$. A configuration of $M$ can be written with $O(s)$ bits, and there are at most $2^m$ configurations for some $m = O(s)$. We may let $M$ erase its tape before accepting, so there is one accepting configuration. Then $M$ accepts if and only if it can get from the starting configuration to the accepting one in at most $2^m$ steps. We write this as a formula.

Let $R_k(A, B)$ say that $B$ can be reached from $A$ in at most $2^k$ steps, where $A$ and $B$ are blocks of $O(s)$ variables. $R_0(A, B)$ says that $A = B$ or that one step leads from $A$ to $B$. As in the Cook-Levin theorem, this can be checked locally by a formula of polynomial size. For larger $k$, look for a midpoint $C$:

$$
R_k(A, B) = \exists C\; \bigl( R_{k-1}(A, C) \land R_{k-1}(C, B) \bigr) .
$$

This is correct but useless: the formula contains two copies of the previous one, so its size at least doubles at every level and reaches $2^m$. The universal quantifier removes the doubling by letting one copy serve for both halves:

$$
R_k(A, B) = \exists C\, \forall D\, \forall E\; \Bigl( \bigl( (D, E) = (A, C) \lor (D, E) = (C, B) \bigr) \to R_{k-1}(D, E) \Bigr) .
$$

Now each level adds $O(s)$ symbols, counting a variable as one symbol, and $R_m$ has polynomial size. The quantifiers inside $R_{k-1}$ can be moved to the front, since their variables occur nowhere else. So $x \mapsto R_m(\text{start}_x, \text{accept})$ is a polynomial-time reduction, and TQBF is PSPACE-complete.

## Savitch's theorem

The midpoint idea also answers a question about nondeterminism. For time, every known general way of removing nondeterministic choices costs an exponential loss. For space the loss is at most a square.

**Theorem (Savitch, 1970).** If $f(n) \ge \log_2 n$, every language decided by a nondeterministic machine in space $O(f(n))$ is decided by a deterministic one in space $O(f(n)^2)$.

*Proof.* The configurations of the nondeterministic machine on one input form a directed graph with at most $2^m$ vertices, where $m = O(f(n))$; the condition on $f$ covers the bits for the position on the input tape. If an accepting configuration can be reached, a path without repetitions does it in fewer than $2^m$ steps. Decide "$v$ is reachable from $u$ in at most $2^k$ steps" by trying every vertex $w$ as a midpoint and testing both halves recursively with $k - 1$, the second after the first and in the same memory. The recursion has $m + 1$ levels, each storing three configurations of $O(m)$ bits. The total is $O(m^2) = O(f(n)^2)$. If $f(n)$ is not easy to compute, run the procedure with the limits $1, 2, 3, \dots$ on the space, and stop when an accepting configuration has been found reachable or when no configuration that needs one more cell is. $\square$

The program runs this on a path of nine vertices, $0 \to 1 \to \dots \to 8$, where the distance from end to end is $8 = 2^3$.

```python
def reach(u, v, k, level=1):
    global calls, deepest
    calls, deepest = calls + 1, max(deepest, level)
    if k == 0:
        return u == v or v == u + 1
    return any(reach(u, w, k - 1, level + 1) and reach(w, v, k - 1, level + 1)
               for w in range(9))

for k in (3, 2):
    calls = deepest = 0
    print(reach(0, 8, k), "levels", deepest, "calls", calls)
```

```output
True levels 4 calls 697
False levels 3 calls 120
```

Four levels are enough for distance 8, while $k = 2$ covers distances up to 4 and rightly fails. The price is time: the same pairs are examined again and again because nothing is written down. A [breadth-first search](../../algorithms-and-data-structures/graph-algorithms/breadth-first-search.md) would look at each vertex once, but it must keep a mark for each, and here the graph is exponentially large.

The square of a polynomial is a polynomial, so nondeterministic polynomial space, written $\mathrm{NPSPACE}$, equals $\mathrm{PSPACE}$. The case $f = \log n$ gives another result: nondeterministic logarithmic space is contained in $\mathrm{SPACE}(\log^2 n)$, which by the space hierarchy theorem is strictly smaller than $\mathrm{PSPACE}$.

## Games

A quantified formula is a game. One player chooses the values of the $\exists$ variables and wants $\varphi$ true, the other chooses those of the $\forall$ variables and wants it false. The formula is true exactly when the first player has a winning strategy. More generally, a position is winning for the player to move if some move leads to a position that is losing for the opponent, and losing if none does.

Take a two-player game with full information in which positions have polynomial size, moves can be listed in polynomial space and every play ends after polynomially many moves. The recursive evaluation needs one position per level, so deciding who wins is in $\mathrm{PSPACE}$. Several games of this kind, generalised to boards of any size, are PSPACE-complete; Hex is one. The limit on the number of moves is essential. Generalised chess without a rule that ends long games can last exponentially many moves, and it is complete for $\mathrm{EXP}$. These completeness results are quoted here without proof.

## Common mistakes

- **Speaking of the complexity of one board.** Ordinary $8 \times 8$ chess has finitely many positions, so asymptotically it is a constant. The classes speak of families of boards that grow.
- **Taking the game graph as the input.** If the whole graph of positions is given, winning positions are found in linear time. The difficulty comes from a graph exponentially larger than its description.
- **Claiming that PSPACE is known to be larger than NP or P.** It is believed, not proved. Known is that at least one of $\mathrm P \subseteq \mathrm{PSPACE}$ and $\mathrm{PSPACE} \subseteq \mathrm{EXP}$ is strict.
- **Expecting short certificates.** A winning strategy must answer every line of play, and written out it may be exponentially long. No general way to compress it to polynomial length is known.

## Where this leads

PSPACE is a ceiling for many models that seem stronger than ordinary computers. The next page shows that [polynomial time with coin tosses or with qubits](randomised-and-quantum-complexity-classes.md) stays inside it, by the same method: run through exponentially many histories one at a time, and keep a running total.

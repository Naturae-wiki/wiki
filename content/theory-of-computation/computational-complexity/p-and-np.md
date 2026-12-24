---
id: theory-of-computation/computational-complexity/p-and-np
title: P and NP
summary: Problems that can be solved in polynomial time, problems whose solutions can be checked in polynomial time, and the open question between them.
prerequisites: [theory-of-computation/computational-complexity/time-and-space-complexity]
tags: [complexity-theory, complexity-classes, nondeterminism]
aliases: [classi P e NP, problema P contro NP, P versus NP]
references:
  - title: "P versus NP problem"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/P_versus_NP_problem
    license: CC-BY-SA-4.0
    note: Checked the verifier and nondeterministic definitions, the names and dates of the question, and the status of factoring.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A finished sudoku can be checked in a minute; filling in the empty one may take an evening. The same imbalance appears in timetables, routes and packing problems: a proposed solution is quick to verify, while the obvious way to find one is to try an enormous number of candidates. The class P contains the problems that can be solved in polynomial time, the class NP those whose solutions can be checked in polynomial time. Whether the two classes are equal, that is, whether quick checking always implies quick solving, is the best-known open question in computer science.

## Two definitions

Both classes contain decision problems, written as languages: the set of inputs whose answer is yes. [Time](time-and-space-complexity.md) is the worst-case number of steps of a Turing machine as a function of the input length $n$.

- $\mathrm P$ is the class of languages decided by a deterministic machine in time $O(n^k)$ for some constant $k$.
- $\mathrm{NP}$ is the class of languages $L$ for which there are a polynomial $p$ and a polynomial-time machine $V$, the **verifier**, such that for every input $x$

$$
x \in L \iff \text{there is a string } c \text{ with } |c| \le p(|x|) \text{ and } V \text{ accepts } (x, c) .
$$

The string $c$ is a **certificate** for $x$. The definition is one-sided. If the answer is yes, at least one certificate convinces the verifier; if it is no, nothing does. It does not say how to find a certificate, and it promises no short evidence for a "no". The length limit matters: without it, the time to write the certificate down could already be too much.

The letters stand for *nondeterministic polynomial*. A nondeterministic machine may have several allowed moves in a configuration, and it accepts if at least one sequence of choices leads to acceptance. $\mathrm{NP}$ is also the class of languages decided by such machines when every sequence of choices ends within polynomial time. The two descriptions agree. Given a verifier, a nondeterministic machine writes a certificate symbol by symbol, choosing freely, and then runs $V$. Given a nondeterministic machine, take as certificate the list of its choices; the verifier follows them and checks that the run accepts.

## Worked example: subset sum

**Subset sum.** Given positive integers $a_1, \dots, a_m$ and a target $T$, is there a subset whose sum is $T$?

Take the numbers 3, 5, 6, 10 and $T = 14$. A certificate is a choice of yes or no for each number. For "yes, yes, yes, no" the verifier computes $3 + 5 + 6 = 14$ and accepts. In general it makes at most $m$ additions and one comparison, which takes polynomial time in the length of the input. So subset sum is in $\mathrm{NP}$.

Solving the instance without a hint means looking for the right leaf of the tree in the figure. There are $2^4 = 16$ subsets, and one of them works. For $T = 17$ there is none, and the plain method has to go through all 16 before it can say no.

![The sixteen subsets of 3, 5, 6 and 10 as a tree of four yes or no choices, with the sum of each at the bottom. The thick path, yes, yes, yes, no, is a certificate for the target 14: checking it means following one path, whereas searching blindly may mean visiting every leaf.](../../../figures/theory-of-computation/computational-complexity/subset-sum-tree.svg)

```python
from itertools import product

def verify(numbers, target, choice):
    return sum(a for a, c in zip(numbers, choice) if c) == target

def solve(numbers, target):
    tried = 0
    for choice in product([True, False], repeat=len(numbers)):
        tried += 1
        if verify(numbers, target, choice):
            return choice, tried
    return None, tried

print(solve([3, 5, 6, 10], 14))
print(solve([3, 5, 6, 10], 17))
```

```output
((True, True, True, False), 2)
(None, 16)
```

With 100 numbers there are $2^{100} \approx 1.27 \times 10^{30}$ subsets. At $10^9$ subsets per second the full search takes about $4 \times 10^{13}$ years, while checking one certificate still needs at most 100 additions. Better algorithms than blind search are known, but none that runs in polynomial time in the length of the input.

## Where NP lies

$$
\mathrm P \subseteq \mathrm{NP} \subseteq \mathrm{PSPACE} \subseteq \mathrm{EXP} .
$$

**P is contained in NP.** If a machine decides $L$ in polynomial time, let the verifier ignore the certificate and run that machine. The empty string is a certificate for each yes instance.

**NP is contained in PSPACE.** Over a two-symbol alphabet there are fewer than $2^{p(n)+1}$ strings of length at most $p(n)$. Try them one after another and run $V$ on each, erasing the work between trials. The space is that of one certificate and one run of $V$, so it is polynomial. The time is at most $2^{p(n)+1}$ times a polynomial, which also shows directly that $\mathrm{NP} \subseteq \mathrm{EXP}$.

So every problem in $\mathrm{NP}$ can be solved, given exponential time. "NP" does not mean "not polynomial": the easy problems are in it too.

## Which problems are where

Many problems that seem to call for a search are in $\mathrm P$ because somebody found a structure that replaces it. Is there a path between two vertices of a graph? There may be exponentially many paths, but exploring outward from the start and marking the vertices already seen settles it in linear time. Does a graph have a closed walk through every edge exactly once? It is enough to look at degrees and connectivity, as [Euler's theorem](../../discrete-mathematics/graph-theory/eulerian-and-hamiltonian-paths.md) says.

Change "every edge" to "every vertex" and the question becomes the Hamiltonian cycle problem. The ordering of the vertices is a certificate, checked by looking up each edge, so the problem is in $\mathrm{NP}$, but no polynomial algorithm is known. The same holds for subset sum, for colouring a graph with three colours and for satisfying a logical formula.

Now ask for the opposite: is it true that a graph has *no* Hamiltonian cycle? No certificate of polynomial length is known that would work for every such graph. The class of languages whose complement is in $\mathrm{NP}$ is called $\mathrm{coNP}$. A language in $\mathrm P$ has its complement in $\mathrm P$ (swap the two answers), so if $\mathrm P = \mathrm{NP}$ then $\mathrm{NP} = \mathrm{coNP}$. Whether $\mathrm{NP} = \mathrm{coNP}$ is also open.

## Finding is no harder than deciding, for subset sum

The classes speak of yes or no, but in practice we want the subset itself. Suppose a procedure $A$ answers subset sum. Ask first whether there is a solution at all. If there is, take $a_1$ and ask $A$ whether the remaining numbers can reach $T$. If yes, drop $a_1$; if no, every solution uses $a_1$, so keep it and lower the target to $T - a_1$. Continue with $a_2$, and so on.

On the example, asking about $\{5, 6, 10\}$ and 14 gives no, so 3 is kept and the target becomes 11. Then $\{6, 10\}$ and 11 gives no: keep 5, target 6. Then $\{10\}$ and 6 gives no: keep 6, target 0. The empty set reaches 0, so 10 is dropped. After $m + 1$ questions the subset is known. If $A$ runs in polynomial time, so does the search.

## The question

Is $\mathrm P = \mathrm{NP}$? Stephen Cook stated the problem in 1971, and Leonid Levin formulated it independently in 1973. A proof of equality would have to show that every problem with a polynomial verifier also has a polynomial solver. A proof of inequality would have to show that some problem in $\mathrm{NP}$ defeats *every* polynomial algorithm, including those nobody has thought of. Failing to find a fast algorithm is not such a proof.

Most researchers expect the classes to differ, since decades of work on thousands of problems have produced no fast algorithm for the hardest ones. If they were equal with practical algorithms, most cryptography in use would fall, because a key can be checked quickly and could then be found quickly. A proof of equality might, on the other hand, give an algorithm with a useless exponent, or none explicitly.

The hierarchy theorem gives $\mathrm P \ne \mathrm{EXP}$, so in the chain above at least one inclusion is strict. It does not tell which.

## Common mistakes

- **Taking the size of a number for the length of the input.** Subset sum can be solved by a table with one entry for each number and each partial sum up to $T$, about $mT$ steps. This is not polynomial: $T$ is written with about $\log_2 T$ digits, so 60 more bits in $T$ multiply the table by $2^{60}$.
- **Calling NP problems "unsolvable".** They are decidable, all of them, unlike the [halting problem](../computability/halting-problem.md).
- **Thinking that every problem outside P is in NP.** The halting problem is in neither class, since every problem in $\mathrm{NP}$ is decidable. Needing more than polynomial time does not by itself give short certificates.
- **Reading worst case as every case.** Large instances of hard problems are often solved in practice.
- **Assuming that problems in NP with no known fast algorithm are all equally hard.** Factoring an integer, put as a yes or no question, is in both $\mathrm{NP}$ and $\mathrm{coNP}$, and is not believed to be among the hardest problems of $\mathrm{NP}$.

## Where this leads

This page refines the time classes by adding certificates. The next step is to compare problems within $\mathrm{NP}$: some of them, called NP-complete, are such that a polynomial algorithm for one would give $\mathrm P = \mathrm{NP}$. Polynomial space, randomised algorithms and quantum computers are then compared with these two classes.

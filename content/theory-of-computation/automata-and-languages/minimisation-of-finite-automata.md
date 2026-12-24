---
id: theory-of-computation/automata-and-languages/minimisation-of-finite-automata
title: Minimisation of finite automata
summary: The smallest automaton for a regular language, unique up to names, and the Myhill-Nerode theorem.
prerequisites: [theory-of-computation/automata-and-languages/finite-automata, discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders]
tags: [automata, formal-languages, algorithms]
aliases: [minimizzazione di automi a stati finiti, teorema di Myhill-Nerode, DFA minimization]
references:
  - title: "DFA minimization"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/DFA_minimization
    license: CC-BY-SA-4.0
    note: Checked uniqueness of the minimal automaton, Moore's refinement and its cost, Hopcroft's bound, and the status of minimising nondeterministic automata.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two deterministic automata can look quite different and accept the same strings. One may carry states that no input reaches, or several states that do the same job under different names. Minimisation removes this redundancy. The surprising part is that the result does not depend on where we started: each regular language has exactly one smallest deterministic automaton, apart from the names of its states. The reason is that the states of the smallest automaton are facts about the language itself. Each one stands for a distinct answer to the question "given what has been read, which continuations lead to acceptance?"

Throughout, automata are [deterministic and complete](finite-automata.md): each state has exactly one transition on each symbol.

## Equivalent states

Let $M = (Q, \Sigma, \delta, q_0, F)$ be a DFA and $\hat\delta(q, w)$ the state reached from $q$ by reading $w$. States $p$ and $q$ are **equivalent**, written $p \equiv q$, if for every string $w$

$$
\hat\delta(p, w) \in F \iff \hat\delta(q, w) \in F .
$$

A string for which this fails **distinguishes** the two states. The empty string distinguishes an accepting state from a rejecting one. Equivalence of states is an [equivalence relation](../../discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders.md), so it divides $Q$ into classes.

It also respects the transitions: if $p \equiv q$ then $\delta(p, c) \equiv \delta(q, c)$ for each symbol $c$, because a string $w$ that distinguished the successors would make $cw$ distinguish $p$ from $q$. This lets us merge each class into a single state. The merged machine has the classes as states, the transition $[q] \to [\delta(q, c)]$ on $c$, the start state $[q_0]$, and as accepting states the classes contained in $F$. The transition is well defined by what was just shown, and after any input the merged machine is in the class of the state that $M$ would be in. So it accepts the same language.

## Finding the classes by refinement

Testing all strings $w$ is impossible, since there are infinitely many. Instead, build the classes by length. Let $p \equiv_k q$ mean that no string of length at most $k$ distinguishes $p$ and $q$. Then $\equiv_0$ has the two classes $F$ and $Q \setminus F$ (when both are non-empty), and

$$
p \equiv_{k+1} q \iff p \equiv_k q \ \text{ and } \ \delta(p, c) \equiv_k \delta(q, c) \text{ for each } c \in \Sigma ,
$$

because a non-empty string of length at most $k+1$ is a first symbol $c$ followed by a string of length at most $k$.

Each round either splits some class or changes nothing. If a round changes nothing, the next one applies the same rule to the same partition, so nothing changes from then on, and $\equiv_k$ is $\equiv$. With $n$ states there are at most $n$ classes, and we begin with two, so there are at most $n - 2$ rounds that split and one more that confirms. This is Moore's algorithm. With $s$ symbols a round can be done in $O(ns)$ time, for $O(n^2 s)$ in the worst case. Hopcroft's algorithm chooses more carefully which classes to use for splitting and needs $O(ns \log n)$.

States that cannot be reached from $q_0$ must be removed first, for instance by a graph search. Merging alone would keep them, since such a state may be equivalent to no other.

## Worked example

The automaton below recognises the strings over $\{a, b\}$ that contain $aaa$, with some waste. The start state is A, and E and F accept.

| state | on $a$ | on $b$ |
|---|---|---|
| A | B | C |
| B | D | C |
| C | B | A |
| D | E | A |
| E | F | E |
| F | E | F |
| G | D | G |

No transition from another state enters G, and it is not the start state, so it is unreachable and is dropped. Then refine.

- Start: $\{A, B, C, D\}$ and $\{E, F\}$.
- Round 1: on $a$, state D goes to an accepting state while A, B and C do not. On $b$ all four stay among the rejecting states. The classes are $\{A, B, C\}, \{D\}, \{E, F\}$.
- Round 2: on $a$, state B goes to D while A and C go to B. The classes are $\{A, C\}, \{B\}, \{D\}, \{E, F\}$.
- Round 3: A and C both go to B on $a$, and on $b$ to C and A, which are in one class. E and F also agree. Nothing splits, so we stop.

Six reachable states have become four, and these have a clear meaning: the current run of $a$'s has length 0, 1 or 2, or three in a row have been seen.

![Left: the automaton with six reachable states, with dashed boxes around the two pairs of equivalent states. Right: the minimal automaton obtained by merging each pair, whose states count the current run of the letter a up to three. Double rings mark accepting states.](../../../figures/theory-of-computation/automata-and-languages/minimal-automaton.svg)

The algorithm is short enough to write out. A state's signature is its own class followed by the classes of its successors, and states with equal signatures stay together.

```python
delta = {"A": "BC", "B": "DC", "C": "BA", "D": "EA", "E": "FE", "F": "EF", "G": "DG"}
accepting = {"E", "F"}

reach, todo = {"A"}, ["A"]
while todo:
    for r in delta[todo.pop()]:
        if r not in reach:
            reach.add(r)
            todo.append(r)

cls = {q: int(q in accepting) for q in sorted(reach)}
while True:
    groups = {}
    for q in cls:
        signature = (cls[q],) + tuple(cls[r] for r in delta[q])
        groups.setdefault(signature, []).append(q)
    print(["".join(g) for g in groups.values()])
    if len(groups) == len(set(cls.values())):
        break
    cls = {q: i for i, g in enumerate(groups.values()) for q in g}
```
```output
['ABC', 'D', 'EF']
['AC', 'B', 'D', 'EF']
['AC', 'B', 'D', 'EF']
```

## The Myhill-Nerode theorem

Now forget the automaton and look at the language $L$ alone. Call strings $x$ and $y$ equivalent, $x \sim_L y$, if for every string $z$ we have $xz \in L \iff yz \in L$. No future can tell them apart.

**Theorem.** $L$ is regular if and only if $\sim_L$ has finitely many classes. In that case the number of classes is the smallest number of states of a complete DFA for $L$.

*A DFA has at least as many states as there are classes.* If $x$ and $y$ lead a DFA for $L$ to the same state, then $xz$ and $yz$ also end in one state for any $z$, so $x \sim_L y$. Strings from different classes therefore lead to different states. In particular, a regular language has finitely many classes.

*The classes themselves form a DFA.* Suppose there are finitely many. Take the classes $[x]$ as states, $[\varepsilon]$ as start, the transition $[x] \to [xc]$ on $c$, and accept in $[x]$ when $x \in L$. If $x \sim_L y$ then $xc \sim_L yc$ (use $cz$ as the continuation), so the transition is well defined, and taking $z = \varepsilon$ shows that acceptance is too. After reading $w$ the machine is in $[w]$, so it accepts exactly $L$.

*Uniqueness.* Let $M$ be a DFA for $L$ with this smallest number of states. All its states are reachable, or one could be deleted. Send each state to the class of the strings that lead to it. This is well defined by the first part, it hits each class, and since the two sets have the same finite size it is one to one. It carries transitions to transitions, the start to the start and accepting states to accepting states. So $M$ is the machine of classes with other names.

The refinement algorithm reaches this machine. After it, states are reachable and pairwise distinguishable. Two strings leading to different states are then separated by some continuation, so there are no more states than classes.

## Using the theorem

To show that a language is not regular, exhibit infinitely many strings no two of which are equivalent. For $\{a^n b^n : n \ge 0\}$ take $a, aa, aaa, \dots$ If $i \ne j$, the continuation $b^i$ puts $a^i b^i$ in the language and $a^j b^i$ outside it. This is often shorter than the [pumping lemma](pumping-lemma.md), and it cannot fail in principle: every non-regular language has such an infinite set.

The theorem also gives exact sizes. For the strings over $\{a, b\}$ whose $k$th letter from the end is $a$, any two different strings of length $k$ differ at some position $i$, and appending $i - 1$ letters brings that position to the $k$th place from the end. So all $2^k$ of them are inequivalent, and no DFA has fewer than $2^k$ states, although $k + 1$ are enough for a nondeterministic one.

Finally, two DFAs accept the same language exactly when their minimal forms agree up to names, which gives an efficient test of equality.

## Common mistakes

- Merging two states because their successors agree while one accepts and the other does not. The first partition must separate them.
- Leaving out the rejecting trap state. With incomplete automata the counts in the theorem change by one for some languages.
- Expecting the same for nondeterministic automata. A smallest NFA need not be unique, and no polynomial-time algorithm for finding one is known.

## Where this leads

Generators of lexical analysers turn [regular expressions](regular-expressions.md) into automata and minimise them to save table space. The idea of merging what no experiment can distinguish returns in hardware design, where sequential circuits are simplified in the same way, and in the comparison of concurrent processes.

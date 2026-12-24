---
id: theory-of-computation/automata-and-languages/finite-automata
title: Finite automata
summary: Machines with a fixed number of states that read a string once, deterministic or not, and why both kinds are equally strong.
prerequisites: [theory-of-computation/automata-and-languages/formal-languages]
tags: [automata, formal-languages, theory-of-computation]
aliases: [automi a stati finiti, automi finiti, finite-state machines]
references:
  - title: "Finite-state machine"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Finite-state_machine
    license: CC-BY-SA-4.0
    note: Checked the definition as a quintuple, the acceptance condition, the difference between deterministic and nondeterministic machines and the powerset construction.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A turnstile, a lift controller and a program that checks the format of a date have something in common. Each receives a sequence of events, one at a time, and at every moment it needs to remember only which of a few situations it is in. A finite automaton is the mathematical model of such a device. It has a fixed, finite set of states; it reads its input once from left to right, changing state at each symbol; and at the end it answers yes or no according to the state it is in. The input may be a million symbols long, but the memory does not grow with it. All that the machine knows about the past is its current state.

## Deterministic automata

A **deterministic finite automaton** (DFA) is a quintuple $(Q, \Sigma, \delta, q_0, F)$ in which

- $Q$ is a finite set of states and $\Sigma$ is an alphabet;
- $\delta : Q \times \Sigma \to Q$ is the transition function: in state $q$, on symbol $c$, go to $\delta(q, c)$;
- $q_0 \in Q$ is the start state and $F \subseteq Q$ is the set of accepting states.

Extend $\delta$ from symbols to strings by $\hat\delta(q, \varepsilon) = q$ and $\hat\delta(q, wc) = \delta(\hat\delta(q, w), c)$. The automaton **accepts** $w$ if $\hat\delta(q_0, w) \in F$, and the language it **recognises** is the set of all the strings it accepts. A language recognised by some DFA is called **regular**.

Recognising a language means accepting its strings *and* rejecting all others. A machine that accepts everything does not recognise the strings of even length, even though it accepts all of them.

## Example: multiples of three in binary

Read a binary number from its most significant digit and decide whether it is divisible by 3. The value itself can be arbitrarily large, so it cannot be stored in a state. Its remainder can. If the digits read so far have value $v$, then after a further digit $d$ the value is $2v + d$, and its remainder modulo 3 depends only on $d$ and on the remainder of $v$. So take $Q = \{0, 1, 2\}$, start in 0, accept in 0, and let

$$
\delta(r, d) = (2r + d) \bmod 3 .
$$

| state $r$ | on 0 | on 1 |
|---|---|---|
| 0 | 0 | 1 |
| 1 | 2 | 0 |
| 2 | 1 | 2 |

On the input $1001$ the states are $0, 1, 2, 1, 0$, so it is accepted; the number is 9. On $1011$ they are $0, 1, 2, 2, 2$, so it is rejected, and indeed $11 = 3 \cdot 3 + 2$. By induction on the length, after any string the state is the value of that string modulo 3, which proves the machine correct. The empty string is accepted under the convention that its value is 0.

The example shows how to design a DFA. Ask what must be remembered about the part already read so that the final answer can still be found. Each possible content of this memory is a state, and there must be finitely many.

## Nondeterministic automata

In a **nondeterministic finite automaton** (NFA) a state may have several transitions on the same symbol, or none. The transition function gives a *set* of states, $\delta : Q \times (\Sigma \cup \{\varepsilon\}) \to \mathcal{P}(Q)$, where $\mathcal{P}(Q)$ is the set of subsets of $Q$. It may include $\varepsilon$-transitions, which change state without reading a symbol. The NFA accepts $w$ if *at least one* sequence of choices reads the whole of $w$ and ends in an accepting state.

Nondeterminism is not randomness, and it does not describe a real device. It is a convenient way to say "there exists a path". A string is rejected when all paths fail, and a failed path does no harm if another succeeds.

Take the strings over $\{a, b\}$ whose second letter from the end is $a$. A machine that reads from left to right does not know when the end is near. The NFA in panel (a) of the figure simply guesses: it waits in state 0 and on some $a$ moves to state 1, betting that exactly one letter follows. A wrong bet leads to a path that dies, because state 2 has no way out, or one that ends too early in state 1.

![Panel (a): a nondeterministic automaton for strings whose second letter from the end is a. Panel (b): the deterministic automaton obtained from it, whose states are the sets of states the first one could be in after reading the same input. Double rings are accepting states.](../../../figures/theory-of-computation/automata-and-languages/subset-construction.svg)

## The subset construction

**Theorem.** For every NFA there is a DFA that recognises the same language.

*Construction.* Instead of following one path, follow them all at once. After reading a string, the NFA $N$ may be in several states; the DFA $D$ keeps this whole set as its single state. For a set $S$ of states of $N$, let $E(S)$ be the set of states reachable from $S$ by zero or more $\varepsilon$-transitions. The states of $D$ are subsets of $Q$, the start state is $E(\{q_0\})$, and

$$
\delta_D(S, c) = E\Big( \bigcup_{q \in S} \delta(q, c) \Big) .
$$

A set is accepting if it contains at least one accepting state of $N$.

*Proof.* We show by induction on $|w|$ that after reading $w$, $D$ is in the set of all states that $N$ can reach by reading $w$. For $w = \varepsilon$ this set is $E(\{q_0\})$, by definition. For $w = uc$, a path of $N$ reading $uc$ first reads $u$ and arrives at some $q$, then takes a transition on $c$, then possibly some $\varepsilon$-transitions. By the induction hypothesis the possible $q$ form exactly the state $S$ of $D$ after $u$, so the possible end points form exactly $\delta_D(S, c)$. Therefore $D$ accepts $w$ if and only if some path of $N$ on $w$ ends in an accepting state. There are at most $2^{|Q|}$ subsets, so $D$ is finite. $\blacksquare$

The converse is immediate, since a DFA is an NFA in which each choice has exactly one option. So the two kinds recognise the same languages.

*Worked out.* For the NFA of panel (a), start with $\{0\}$. On $a$ it becomes $\{0, 1\}$, on $b$ it stays $\{0\}$. From $\{0, 1\}$, state 0 contributes $\{0, 1\}$ on $a$ and $\{0\}$ on $b$, while state 1 contributes $\{2\}$ on both, so we get $\{0,1,2\}$ and $\{0,2\}$. From $\{0,1,2\}$ the results are the same as from $\{0,1\}$, because state 2 contributes nothing; from $\{0,2\}$ they are the same as from $\{0\}$. No new sets appear, so the construction stops with the four states of panel (b). The other four subsets are never reached and can be left out.

## The price of determinism

Generalise the example to "the $k$-th letter from the end is $a$". An NFA needs $k + 1$ states. The program below counts the reachable subsets.

```python
def reachable_subsets(k):
    def step(S, c):
        T = {q + 1 for q in S if 0 < q < k}
        if 0 in S:
            T |= {0, 1} if c == "a" else {0}
        return frozenset(T)
    seen, todo = set(), [frozenset({0})]
    while todo:
        S = todo.pop()
        if S not in seen:
            seen.add(S)
            todo += [step(S, "a"), step(S, "b")]
    return len(seen)

print([reachable_subsets(k) for k in range(1, 9)])
```

```output
[2, 4, 8, 16, 32, 64, 128, 256]
```

The count $2^k$ is not a defect of the construction: no DFA for this language has fewer states. Suppose one did. There are $2^k$ strings of length $k$, so two different ones, $u$ and $v$, would lead to the same state. They differ at some position $i$, where one has $a$ and the other $b$. Append $i - 1$ further letters to both. Position $i$ is now followed by $(k - i) + (i - 1) = k - 1$ letters, so it is the $k$-th from the end, and exactly one of the two strings is in the language. But from a common state the same letters lead to the same answer, a contradiction.

So nondeterminism adds no recognising power, but it can make a description exponentially shorter.

## Combining automata

If $L$ is regular, so is its complement: in a DFA for $L$, exchange accepting and non-accepting states. This step fails on an NFA. A string may have one accepting path and one rejecting path, and after the exchange it would still be accepted. Convert to a DFA first.

If $L_1$ and $L_2$ are regular, so is $L_1 \cap L_2$. Run the two DFAs side by side, using pairs $(q_1, q_2)$ as states, and accept when both components accept. With "at least one accepts" the same machine recognises the union.

## Limits and connections

A finite automaton cannot count without bound. To recognise $\{a^n b^n : n \ge 0\}$ a machine would need to remember how many $a$s it has seen, and no finite set of states can hold every possible number. The [pumping lemma](pumping-lemma.md) turns this remark into a proof. A particular real computer also has finitely many states, but so many that a model with unbounded memory, the [Turing machine](../computability/turing-machines.md), describes it more usefully.

[Regular expressions](regular-expressions.md) describe exactly the regular languages, and text search tools translate them into automata of the kinds seen here. In hardware, the same model with a register for the state becomes a [finite state machine](../../computer-architecture/digital-logic/finite-state-machines.md), usually with outputs at each step instead of a single answer at the end.

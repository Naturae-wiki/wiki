---
id: theory-of-computation/automata-and-languages/pushdown-automata
title: Pushdown automata
summary: Finite automata with a stack, which recognise exactly the context-free languages.
prerequisites: [theory-of-computation/automata-and-languages/context-free-grammars, theory-of-computation/automata-and-languages/finite-automata, algorithms-and-data-structures/data-structures/stacks-and-queues]
tags: [automata, formal-languages, theory-of-computation]
aliases: [automi a pila, automa a pila, automi push-down]
references:
  - title: "Pushdown automaton"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pushdown_automaton
    license: CC-BY-SA-4.0
    note: Checked the definition, the two modes of acceptance, the machine built from a grammar, the weakness of deterministic machines and the power of two stacks.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A reader who checks whether brackets are balanced has to remember which brackets are still open. How many there are is not bounded in advance, so a finite set of states is not enough. But the memory is used in a disciplined way: the next closing bracket must match the most recently opened one, and once matched that one can be forgotten. Last in, first out is the discipline of a [stack](../../algorithms-and-data-structures/data-structures/stacks-and-queues.md). A pushdown automaton is a [finite automaton](finite-automata.md) that is given one stack. The stack can grow without limit, but only its top can be seen or changed. This turns out to be exactly the memory needed for a [context-free grammar](context-free-grammars.md).

## Definition

A **pushdown automaton** (PDA) consists of a finite set $Q$ of states with a start state $s$ and a set $F$ of accepting states, an input alphabet $\Sigma$, a finite stack alphabet $\Gamma$, and a finite set of **moves**. A move is written

$$
p \xrightarrow{\;c,\ X \to \gamma\;} q
$$

and means: in state $p$, read $c$ from the input, pop $X$ from the top of the stack, push the string $\gamma \in \Gamma^*$ so that its first symbol ends on top, and go to state $q$. Here $c$ is a symbol of $\Sigma$ or $\varepsilon$ (read nothing), and $X$ is a symbol of $\Gamma$ or $\varepsilon$ (pop nothing). A move can be used only if the next input symbol is $c$ and the top of the stack is $X$, where these are not $\varepsilon$.

A **configuration** is a triple: the state, the part of the input not yet read, and the contents of the stack. The machine starts in $s$ with the whole input and an empty stack. Several moves may be possible at once, so the machine is nondeterministic, like an NFA. It **accepts** $w$ if at least one sequence of moves reads all of $w$ and ends in an accepting state with an empty stack.

Books differ on the last condition. Some ask only for an accepting state, others only for an empty stack, starting then with one symbol on it. The class of recognised languages is the same. For instance, a machine that accepts by state alone can be given a new accepting state, entered from the old ones, that pops whatever is left. A marker $Z$ pushed at the very start lets a machine notice, by seeing $Z$, that nothing else is left.

## Example: equal blocks

The machine in panel (a) of the figure recognises $\{a^nb^n : n \ge 0\}$. It pushes the marker $Z$, pushes one $A$ for each $a$, passes to state $q$ without reading, pops one $A$ for each $b$, and pops $Z$ to finish.

![Panel (a): the state diagram of a machine for equal blocks of a and b, and its stack at each moment of the accepting run on aabb. Panel (b): the stack of the machine built from a grammar for the same language, on the same word. The top of each stack is the uppermost cell.](../../../figures/theory-of-computation/automata-and-languages/pushdown-runs.svg)

*Why it is right.* On any accepting path the machine reads some $a$s in state $p$, moves to $q$ once and never comes back, then reads some $b$s. So the word is $a^ib^j$. When the path leaves $q$, the marker is on top, so all $i$ symbols $A$ have been popped, one for each $b$, and $i = j$. Conversely, for $a^nb^n$ the path that waits in $p$ for exactly $n$ letters succeeds.

## Nondeterminism matters here

For finite automata, nondeterminism adds no recognising power. For pushdown automata it does. Consider the palindromes of even length over $\{a, b\}$, the words $uu^R$, where $u^R$ is $u$ reversed. A PDA pushes the letters of $u$, guesses that the middle has been reached, and then compares each further letter with the one it pops. The program below follows all guesses together, keeping the set of configurations that are still alive.

```python
def palindrome_run(word):
    live = {("push", ""), ("pop", "")}      # the guess may come at once
    sizes = [len(live)]
    for c in word:
        new = set()
        for state, stack in live:           # top of the stack is stack[0]
            if state == "push":
                new |= {("push", c + stack), ("pop", c + stack)}
            elif stack and stack[0] == c:
                new.add(("pop", stack[1:]))
        live = new
        sizes.append(len(live))
    return ("pop", "") in live, sizes

for w in ["abba", "abab", "aaaa", "aaa"]:
    print(w, *palindrome_run(w))
```

```output
abba True [2, 2, 2, 3, 3]
abab False [2, 2, 2, 2, 2]
aaaa True [2, 2, 3, 3, 4]
aaa False [2, 2, 3, 3]
```

A **deterministic** PDA has at most one possible move in every configuration. The equal blocks can be recognised by one, because the first $b$ announces that the middle has been passed. Nothing announces the middle of a palindrome, and it can be proved that no deterministic PDA recognises this language. The subset construction cannot be copied, because the live configurations have different stacks.

## From a grammar to a machine

**Theorem.** A language is context-free if and only if some pushdown automaton recognises it.

The first half says that the stack can hold the part of the derivation still to be done. Given a grammar with start variable $S$, use a start state $s$, a state $m$ that is the only accepting one, the opening move $\varepsilon, \varepsilon \to S$ from $s$ to $m$, and these moves from $m$ to itself:

- *expand*: $\varepsilon, A \to \beta$ for each rule $A \to \beta$ of the grammar;
- *match*: $c, c \to \varepsilon$ for each terminal $c$.

Panel (b) shows the run in state $m$ for $S \to aSb \mid \varepsilon$. Put the letters already read in front of the stack contents, read from the top, and leave out repetitions: $S,\ aSb,\ aaSbb,\ aabb$. This is the leftmost derivation of the word.

*Proof.* Claim: $m$ can be reached with $x$ read and $\alpha$ on the stack only if $S \Rightarrow^* x\alpha$. At the beginning $x = \varepsilon$ and $\alpha = S$. A match moves one letter from the front of $\alpha$ to the end of $x$ and leaves $x\alpha$ unchanged. An expansion applies one rule to the first symbol of $\alpha$. So the claim is preserved, and acceptance, where $\alpha = \varepsilon$, gives $S \Rightarrow^* x$. Conversely, take a leftmost derivation of $w$ and copy it: match terminals while the top is a terminal; when it is a variable, it is the leftmost variable of the current string, so expand it with the rule that the derivation uses next. $\blacksquare$

## From a machine to a grammar

First bring the machine to a simple form that recognises the same language. There is a single accepting state $f$, reached from the old ones by moves that read and pop nothing. Every move either pushes exactly one symbol or pops exactly one. A move that does more is cut into several with new states in between, and a move that does neither is replaced by a push of a dummy symbol followed by its pop.

Now introduce a variable $A_{pq}$ for each pair of states, meant to generate the words that can take the machine from $p$ with an empty stack to $q$ with an empty stack. The start variable is $A_{sf}$. The rules are

- $A_{pp} \to \varepsilon$ for every $p$;
- $A_{pq} \to A_{pr}A_{rq}$ for all $p, q, r$;
- $A_{pq} \to c\,A_{uv}\,d$ whenever some move from $p$ to $u$ reads $c$ and pushes $X$, and some move from $v$ to $q$ reads $d$ and pops the same $X$ ($c$ and $d$ may be $\varepsilon$).

*Every generated word works.* This follows by induction on the length of the derivation. In the third case, the run for $A_{uv}$ takes place on top of $X$ and never needs to look at it, since it also works from an empty stack.

*Every working word is generated.* Use induction on the number of moves. With no moves, $p = q$ and the word is $\varepsilon$. Otherwise the run starts with a push of some $X$. Either the stack becomes empty for the first time before the end, in some state $r$, and the second rule splits the run into two shorter ones. Or it is empty only at the two ends, and then the last move pops the $X$ pushed by the first one. In between the machine goes from $u$ to $v$ without touching $X$, which the third rule describes. $\blacksquare$

**Worked out.** In the machine of panel (a), $Z$ is pushed on entering $p$ and popped on leaving $q$, so $A_{sf} \to A_{pq}$. The symbol $A$ is pushed on $a$ in state $p$ and popped on $b$ in state $q$, so $A_{pq} \to a\,A_{pq}\,b$. The silent move from $p$ to $q$ becomes a push into a new state $r$ and a pop, so $A_{pq} \to A_{rr}$, and $A_{rr} \to \varepsilon$. Together these say $S \to aSb \mid \varepsilon$: the original grammar has come back.

## Limits of one stack

A stack is read by destroying it. To recognise $\{a^nb^nc^n : n \ge 0\}$ a machine could match the $b$s with the $a$s, but then the count is gone when the $c$s arrive. This is only an intuition; the proof uses a pumping argument on parse trees.

Two PDAs cannot in general be run side by side on one stack, which agrees with the fact that context-free languages are not closed under intersection. A PDA and a finite automaton can: use pairs of states, and let the finite automaton stand still on moves that read nothing. So the intersection of a context-free language with a regular one is context-free.

With two stacks the limit disappears. Let one stack hold the tape to the left of a head and the other the rest, with the nearest cell on top in both. Moving the head means popping from one stack and pushing on the other. Such a machine can do whatever a [Turing machine](../computability/turing-machines.md) does.

## Common mistakes

- **Testing for an empty stack without a marker.** No move has the condition "the stack is empty". In this definition emptiness counts only at the end of the run.
- **Assuming that a PDA always stops.** Moves with $\varepsilon$ can be repeated for ever. The machine for $S \to SS \mid \varepsilon$ can expand $S$ without end; such paths do not accept and do no harm.

## Where this leads

The chain finite automaton, pushdown automaton, Turing machine corresponds to a chain of ever larger classes of languages, the Chomsky hierarchy. In a [compiler](../../programming-languages/compilers/compilers-and-interpreters.md), the parser is often in essence a deterministic pushdown automaton: the grammar is restricted, or the input is looked at a little ahead, until the choice of rule is forced.

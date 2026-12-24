---
id: theory-of-computation/automata-and-languages/regular-expressions
title: Regular expressions
summary: Patterns built from union, concatenation and repetition, which describe exactly the languages of finite automata.
prerequisites: [theory-of-computation/automata-and-languages/finite-automata]
tags: [regular-expressions, automata, formal-languages]
aliases: [espressioni regolari, regex]
references:
  - title: "Regular expression"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Regular_expression
    license: CC-BY-SA-4.0
    note: Checked the formal definition, operator precedence, equivalence with finite automata, running times of the matching methods and the power of backreferences.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A finite automaton says how to check a string, step by step. A regular expression says what the string looks like: "some digits, then a point, then two digits". It is built like an arithmetic expression, from small pieces joined by a few operators, and its value is a language instead of a number. The two styles, procedure and description, turn out to have the same power: every regular expression can be turned into a [finite automaton](finite-automata.md) and every finite automaton into a regular expression. That is why you can type a short pattern into an editor and have a simple, fast machine look for it.

## Syntax and meaning

Fix an alphabet $\Sigma$. Regular expressions over $\Sigma$, and the language $L(R)$ that each one denotes, are defined together.

| Expression | Language |
|---|---|
| $\varnothing$ | no strings |
| $\varepsilon$ | the empty string only, $\{\varepsilon\}$ |
| $a$, for $a \in \Sigma$ | $\{a\}$ |
| $R \mid S$ (union) | $L(R) \cup L(S)$ |
| $RS$ (concatenation) | $\{uv : u \in L(R),\ v \in L(S)\}$ |
| $R^*$ (star) | $L(R)^*$, zero or more strings of $L(R)$ in a row |

Nothing else is a regular expression, except that parentheses may be used for grouping. The star binds most tightly, then concatenation, then union, so $a \mid bc^*$ means $a \mid (b(c^*))$. Common abbreviations are $R^+$ for $RR^*$ (one or more) and $R?$ for $R \mid \varepsilon$ (optional). They add convenience but no power.

Some examples over $\{a, b\}$, writing $\Sigma$ for $(a \mid b)$:

- $\Sigma^* a\, \Sigma$: the second letter from the end is $a$.
- $(\Sigma\Sigma)^*$: even length.
- $b^*(ab^*ab^*)^*$: an even number of $a$s.
- $(a \mid ab)^*$: the empty string and the strings that begin with $a$ and do not contain $bb$, as shown for [formal languages](formal-languages.md).

Different expressions may denote the same language, as $(R^*)^*$ and $R^*$ do, or $(a \mid b)^*$ and $(a^* b^*)^*$.

## From expressions to automata

**Theorem (Kleene).** A language is denoted by a regular expression if and only if it is recognised by a finite automaton.

For the first direction we build, for each expression, a nondeterministic automaton with one start state that no arrow enters and one accepting state that no arrow leaves. The construction follows the structure of the expression and is named after Ken Thompson.

![How automata for larger expressions are assembled. A shaded shape is an automaton already built for R or S, with its start at the left and its former accepting state at the right; arrows marked ε change state without reading a symbol.](../../../figures/theory-of-computation/automata-and-languages/thompson-fragments.svg)

- A symbol $a$ is a single arrow labelled $a$; $\varepsilon$ is a single arrow labelled $\varepsilon$; $\varnothing$ is two states with no arrow.
- For $RS$, an $\varepsilon$-arrow leads from the end of the first automaton to the start of the second. A path must cross both, so it reads a string of $L(R)$ and then one of $L(S)$.
- For $R \mid S$, a new start branches to both and both lead to a new end. A path goes through one of them.
- For $R^*$, the arrow back from the end of $R$ to its start allows repetition, and the arrow that skips $R$ allows zero repetitions.

In every case the paths from start to end correspond exactly to the strings of the definition, so by induction on the expression the automaton recognises $L(R)$. Each symbol or operator adds at most two states. An expression with $m$ symbols and operators therefore gives an NFA with at most $2m$ states, and the subset construction can then produce a DFA if one is wanted.

## From automata to expressions

For the other direction, allow arrows to carry regular expressions, and remove the states one at a time without changing the language. First add a new start state $S$ and a new end state $F$, connected with $\varepsilon$-arrows to the old start and from each old accepting state. Merge parallel arrows into one with a union, and treat a missing arrow as $\varnothing$.

To remove a state $k$, consider every pair of other states $i, j$, including $i = j$. A path that goes from $i$ to $j$ by way of $k$ enters $k$, may go round the loop at $k$ any number of times, and leaves. So the new label is

$$
R'_{ij} = R_{ij} \mid R_{ik}\, (R_{kk})^* R_{kj} .
$$

Every path that used $k$ is now covered by the direct arrow, and no new strings are introduced. When only $S$ and $F$ are left, the label of the arrow between them is the expression required. $\blacksquare$

**Example.** Apply this to the DFA that recognises the multiples of 3 written in binary. Its states are the remainders 0, 1, 2, and from $r$ the digit $d$ leads to $(2r + d) \bmod 3$.

![State elimination on the automaton for multiples of 3. Removing state 2 gives state 1 a loop, removing state 1 enlarges the loop at state 0, and removing state 0 leaves a single arrow with the answer.](../../../figures/theory-of-computation/automata-and-languages/state-elimination.svg)

Remove state 2. The only way through it is from 1 back to 1: enter on $0$, loop on $1$, leave on $0$. So state 1 gets the loop $01^*0$. Remove state 1. The way through it is from 0 to 0: enter on $1$, loop on $01^*0$, leave on $1$. The loop at 0 becomes $0 \mid 1(01^*0)^*1$. Remove state 0, and the result is

$$
(0 \mid 1(01^*0)^*1)^* .
$$

An answer like this is hard to believe at sight, so test it. Python's `re` module writes union as `|`, and `fullmatch` asks whether the whole string fits.

```python
import re

multiple_of_3 = re.compile(r"(0|1(01*0)*1)*")
wrong = [n for n in range(10_000)
         if bool(multiple_of_3.fullmatch(f"{n:b}")) != (n % 3 == 0)]
print(wrong)
```

```output
[]
```

By hand, $9$ is $1001$: the outer star is used once, with $1$, then $01^*0$ with no inner ones, then $1$. Removing the states in another order can give a different, equally correct expression, and sometimes a much longer one.

## Matching efficiently

Let the expression have size $m$ and the text length $n$. There are three main methods.

*Simulate the NFA*, keeping the set of states it could be in. Thompson's automaton has at most $2m$ states with at most two arrows out of each, so every symbol costs $O(m)$ and the whole text $O(mn)$.

*Build the DFA first.* Each symbol then costs one table lookup, so matching takes $O(n)$, but the table may have a number of states exponential in $m$. The expression $\Sigma^* a\, \Sigma \cdots \Sigma$ with $k - 1$ final copies of $\Sigma$ is of length proportional to $k$, while its DFA needs $2^k$ states.

*Backtrack*: try one alternative and return to try the next if it fails. Many programming languages do this, because it supports extra features. In bad cases it takes exponential time. Match $(a \mid aa)^* b$ against 30 letters $a$ with no $b$. The run of 30 can be cut into ones and twos in $1\,346\,269$ ways, a Fibonacci number, and a simple backtracking matcher tries them all before giving up. The NFA simulation just updates a small set 30 times. Patterns of this kind, applied to text supplied by an attacker, can be used to stop a service.

## Expressions in programming languages

The patterns of real tools add notation such as `[0-9]`, `.` and `{2,5}`, which abbreviates longer expressions of the kind defined above. Some also go beyond them. A *backreference* such as `(.+)\1` matches a string repeated twice, like `papa`. Over an alphabet with at least two letters, the language of all such repeated strings is not regular, so no finite automaton recognises it, and the theorem above does not apply to these patterns.

Most library functions also have a *search* mode, which looks for a match anywhere in the text. Searching for $R$ is the same as matching the whole text with $\Sigma^* R\, \Sigma^*$. Using a search where a full match was intended is a frequent bug in input validation: a search for `[0-9]+` succeeds on `abc7;`.

## Common mistakes

Precedence causes many errors: $ab^*$ is an $a$ followed by any number of $b$s, not repetitions of $ab$, and $a \mid b^*$ does not contain $ab$. The star also includes zero repetitions, so $a^*$ matches the empty string. And $(R \mid S)^*$ is not $R^* \mid S^*$: the first allows $R$ and $S$ to alternate, the second does not.

Finally, not everything can be described. There is no regular expression for $\{a^n b^n : n \ge 0\}$ or for balanced brackets, since no finite automaton recognises them; the [pumping lemma](pumping-lemma.md) gives the proof. Nested structure needs context-free grammars. Compilers use both: regular expressions to divide the text into words, a grammar to find the structure of the sentences.

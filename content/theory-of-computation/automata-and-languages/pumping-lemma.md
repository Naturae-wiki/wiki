---
id: theory-of-computation/automata-and-languages/pumping-lemma
title: Pumping lemma for regular languages
summary: A repetition property of every regular language, used to prove that some languages are not regular.
prerequisites: [theory-of-computation/automata-and-languages/finite-automata, discrete-mathematics/logic-and-proof/methods-of-proof]
tags: [automata, formal-languages, theory-of-computation]
aliases: [lemma di pompaggio, lemma di iterazione]
references:
  - title: "Pumping lemma for regular languages"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pumping_lemma_for_regular_languages
    license: CC-BY-SA-4.0
    note: Checked the statement with its three conditions, the proof by a repeated state, the use by contradiction and the fact that the converse is false.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To show that a language is regular it is enough to exhibit an automaton. To show that it is not, one must rule out every automaton, and there are infinitely many. The pumping lemma makes this possible by naming a property that all regular languages share. A machine with few states that reads a long string must come back to some state it has already visited. The part of the string read between the two visits forms a loop, and the machine cannot tell whether the loop was travelled once, five times or not at all. So from one long accepted string we obtain infinitely many others. A language without this property cannot be regular.

## Statement

**Pumping lemma.** Let $L$ be a regular language. There is an integer $p \ge 1$, called a *pumping length* of $L$, such that every string $s \in L$ with $|s| \ge p$ can be written as $s = xyz$ with

1. $|y| \ge 1$,
2. $|xy| \le p$,
3. $x y^i z \in L$ for every integer $i \ge 0$.

Here $y^i$ is $y$ repeated $i$ times. For $i = 0$ the middle part disappears and the condition says $xz \in L$; for $i = 1$ we have $s$ itself. The parts $x$ and $z$ may be empty, but $y$ may not. Without condition 1 the lemma would say nothing, since an empty $y$ can always be repeated.

The order of the quantifiers carries the whole meaning: *there is* a $p$ such that *for every* long $s$ in $L$ *there is* a split such that *for every* $i$ the pumped string is in $L$.

## Proof

Let $M$ be a deterministic [finite automaton](finite-automata.md) that recognises $L$, and let $p$ be its number of states. Take $s = s_1 s_2 \cdots s_n \in L$ with $n \ge p$. Let $q_0$ be the start state and $q_t$ the state after $t$ symbols have been read.

Look at the first $p + 1$ states of the run, $q_0, q_1, \dots, q_p$. There are only $p$ different states available, so two of these must coincide: $q_j = q_k$ for some $0 \le j < k \le p$. Cut the string at these two moments:

$$
x = s_1 \cdots s_j, \qquad y = s_{j+1} \cdots s_k, \qquad z = s_{k+1} \cdots s_n .
$$

Then $|y| = k - j \ge 1$ and $|xy| = k \le p$, which are the first two conditions. For the third, $x$ takes $M$ from $q_0$ to $q_j$. The string $y$ takes it from $q_j$ to $q_k = q_j$, back to where it was, so reading $y$ any number of times, including zero, leaves it in $q_j$. Then $z$ takes it from $q_j = q_k$ to $q_n$, which is accepting because $s \in L$. Hence $M$ accepts $xy^iz$ for every $i \ge 0$. $\blacksquare$

**A check on a real automaton.** The DFA for binary multiples of 3 has three states, the remainders, and moves from $r$ to $(2r + d) \bmod 3$ on digit $d$. So $p = 3$ is a pumping length. The string $1001$, which is 9, visits the states $0, 1, 2, 1, 0$. Among the first four, state 1 occurs twice, after one symbol and after three. This gives $x = 1$, $y = 00$, $z = 1$, and the pumped strings are $11$, $1001$, $100001$, $10000001$: the numbers 3, 9, 33 and 129, all multiples of 3.

![Panel (a): the path of the automaton for multiples of 3 on the input 1001, drawn so that the loop through states 1 and 2 is visible. Panel (b): the strings obtained by going round the loop zero, one, two and three times, with their values.](../../../figures/theory-of-computation/automata-and-languages/pumping-loop.svg)

## Using the lemma

The lemma is applied by [contradiction](../../discrete-mathematics/logic-and-proof/methods-of-proof.md). Suppose $L$ is regular, so that some $p$ exists. We do not know its value and must argue for any $p$. We then choose one string $s \in L$ with $|s| \ge p$. We do not control the split, so we must handle every one allowed by conditions 1 and 2. For each split we look for an $i$ such that $xy^iz \notin L$.

It helps to think of a game in which the opponent, who claims that $L$ is regular, picks $p$; you pick $s$; the opponent picks the split; you pick $i$. The language is proved non-regular if you can win whatever the opponent does.

**Example 1: $L = \{a^n b^n : n \ge 0\}$.** Given $p$, choose $s = a^p b^p$. In any allowed split $|xy| \le p$, so $xy$ lies within the first $p$ letters, which are all $a$. Thus $y = a^k$ with $1 \le k \le p$. Pumping with $i = 2$ gives $a^{p+k} b^p$, which is not in $L$ because $p + k \ne p$. No split works, so $L$ is not regular.

For $p = 3$ all the splits can be listed. There are six, and each fails:

```python
def in_language(s):
    n = len(s) // 2
    return s == "a" * n + "b" * n

s, p = "aaabbb", 3
for j in range(p):
    for k in range(j + 1, p + 1):
        x, y, z = s[:j], s[j:k], s[k:]
        pumped = x + y * 2 + z
        print(f"x={x or '-'} y={y} z={z} pumped={pumped} {in_language(pumped)}")
```

```output
x=- y=a z=aabbb pumped=aaaabbb False
x=- y=aa z=abbb pumped=aaaaabbb False
x=- y=aaa z=bbb pumped=aaaaaabbb False
x=a y=a z=abbb pumped=aaaabbb False
x=a y=aa z=bbb pumped=aaaaabbb False
x=aa y=a z=bbb pumped=aaaabbb False
```

The proof does the same for every $p$ at once, which no program can do by enumeration.

**Example 2: $L = \{a^i b^j : i > j \ge 0\}$.** Choose $s = a^{p+1} b^p$. Again $y = a^k$ with $k \ge 1$. Pumping up adds more $a$s and stays in $L$, so it is useless here. Pump *down*: for $i = 0$ the string is $a^{p+1-k} b^p$, and $p + 1 - k \le p$, so it is not in $L$.

**Example 3: $L = \{a^{n^2} : n \ge 0\}$**, the strings of $a$s whose length is a perfect square. Choose $s = a^{p^2}$, which has length at least $p$. With $|y| = k$ and $1 \le k \le p$, the string $xy^2z$ has length $p^2 + k$, and

$$
p^2 < p^2 + k \le p^2 + p < p^2 + 2p + 1 = (p+1)^2 .
$$

The length lies strictly between two consecutive squares, so it is not a square. The language is not regular: squares become too sparse, while pumping produces lengths in steps of constant size.

## Choosing the string

The choice of $s$ decides whether the proof succeeds. For the language of strings with as many $a$s as $b$s, the choice $s = (ab)^p$ leads nowhere, because for $p \ge 2$ the opponent can split off $y = ab$ and all the pumped strings stay in the language. The choice $s = a^p b^p$ works, exactly as in Example 1. The aim is to use condition 2 so that $y$ must fall inside a uniform block.

Sometimes closure properties save the work. If the language $E$ of strings with equal numbers of $a$s and $b$s were regular, so would be its intersection with the regular language $\{a^i b^j : i, j \ge 0\}$, since regular languages are closed under intersection. But that intersection is $\{a^n b^n\}$, which is not regular. So $E$ is not regular either.

## What the lemma does not say

The lemma gives a necessary condition, not a sufficient one. A language may satisfy it and still fail to be regular. Consider

$$
K = \{a^i b^j c^k : i, j, k \ge 0, \text{ and if } i = 1 \text{ then } j = k\} .
$$

$K$ satisfies the lemma with $p = 2$. Take $s \in K$ with $|s| \ge 2$, and let $x = \varepsilon$. If $i = 0$, let $y$ be the first letter, a $b$ or a $c$; without any $a$ there is no condition to violate. If $i = 1$ or $i \ge 3$, let $y = a$; the number of $a$s after pumping is never 1 except when the string is $s$ itself (for $i = 1$), or it is at least 2 (for $i \ge 3$). If $i = 2$, let $y = aa$, so that the number of $a$s becomes $0, 2, 4, \dots$. In all cases the pumped strings stay in $K$.

Yet $K$ is not regular. If a DFA recognised it, two of the strings $ab^0, ab^1, ab^2, \dots$ would lead to the same state, because there are infinitely many strings and finitely many states. Say these are $ab^m$ and $ab^n$ with $m \ne n$. Appending $c^m$ to both must then give the same answer, but $ab^m c^m \in K$ and $ab^n c^m \notin K$.

This last argument, finding infinitely many strings no two of which can share a state, is often simpler than pumping. Developed in full it becomes the Myhill-Nerode theorem, which characterises the regular languages exactly.

## Common mistakes

- **Fixing $p$.** A proof that takes $p = 5$ shows only that 5, or a smaller number, is not a pumping length. The string $s$ must be described in terms of an arbitrary $p$.
- **Choosing the split.** Saying "let $y$ be the last $a$" treats one case. All splits with $|xy| \le p$ and $|y| \ge 1$ must fail.
- **Choosing $s$ outside $L$**, or shorter than $p$. The lemma makes no promise about such strings.
- **Concluding that a language is regular** because it can be pumped. $K$ above is a counterexample.
- **Worrying about finite languages.** They are regular and satisfy the lemma trivially: take $p$ larger than the longest string, and no string is long enough to be tested.

## Where this leads

The same idea returns in a pumping lemma for context-free languages, in which a repeated symbol along a branch of a parse tree lets two pieces be pumped together. The languages $\{a^n b^n\}$ and balanced brackets, which defeat every finite automaton, can be recognised once the automaton is given a stack, and by [Turing machines](../computability/turing-machines.md).

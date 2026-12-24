---
id: information-theory/information-and-entropy/kolmogorov-complexity
title: Kolmogorov complexity
summary: The length of the shortest program that prints a string, a definition of randomness that no program can compute.
prerequisites: [information-theory/information-and-entropy/shannon-entropy, theory-of-computation/computability/halting-problem]
tags: [information-theory, computability, randomness]
aliases: [complessità di Kolmogorov, complessità algoritmica, algorithmic complexity]
references:
  - title: "Open Logic Text: The universal partial computable function"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/computability/computability-theory/universal-part-function.tex
    license: CC-BY-4.0
    note: Checked only the background fact that one partial computable function simulates all others from their index, used for the invariance theorem.
  - title: "Open Logic Text: The halting problem"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/computability/computability-theory/halting-problem.tex
    license: CC-BY-4.0
    note: Checked only that whether the universal function is defined on given arguments cannot be decided.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Compare two strings of a million bits. The first is `01` repeated half a million times. The second was obtained by tossing a coin. A fair coin produces each of them with the same probability, $2^{-1000000}$, so probability does not tell them apart. Yet the first can be dictated over the telephone in a few words, and the second, almost surely, only bit by bit. Kolmogorov complexity turns this difference into a number: the length of the shortest program that prints the string. [Shannon entropy](shannon-entropy.md) belongs to a source of strings. Kolmogorov complexity belongs to a single string, with no source in sight.

## Definition

Fix a universal computer $U$, that is, a machine that can run any program. A program $p$ is a string of bits, and $U(p)$ is its output if it halts. The **Kolmogorov complexity** of a finite string $x$ is

$$
K_U(x) = \min \{\, |p| : U(p) = x \,\},
$$

where $|p|$ is the length of $p$ in bits. The program receives no other input, and everything it needs must be inside it. The minimum exists, because some program prints $x$ and lengths are natural numbers.

## The choice of language matters little

A string may be shorter to describe in one programming language than in another. The difference is bounded.

**Invariance theorem.** For every machine $V$ there is a constant $c_V$ such that $K_U(x) \le K_V(x) + c_V$ for all strings $x$.

*Proof.* Since $U$ is universal, there is a fixed string $d$ that makes it behave like $V$: $U(dp) = V(p)$ for every $p$. Think of $d$ as an interpreter for $V$ written for $U$, in a form that shows where it ends. If $p$ is a shortest program for $x$ on $V$, then $dp$ prints $x$ on $U$, and its length is $K_V(x) + |d|$. Put $c_V = |d|$. $\square$

If both machines are universal, the inequality holds in both directions, so the two complexities differ by at most a constant that does not depend on $x$. From now on write $K$. Statements about $K$ hold up to such a constant. This also means that the complexity of one short string is not a meaningful number: a language may have any particular string built in.

Two bounds follow at once. A program may contain $x$ literally, so $K(x) \le |x| + c$. And the string `01` repeated $m$ times needs a fixed program and the number $m$, so its complexity is at most $\log_2 m + c'$. For $m = 500{,}000$ the number takes 19 bits.

## A toy machine, computed in full

To see the definition at work, take a very weak machine $T$ with two kinds of program. The program `0w` prints $w$. The program `1rrw` prints $w$ repeated $r + 2$ times, where the two bits `rr` give $r$ from 0 to 3. The complexity $K_T$ can be found by running all the programs in order of length.

```python
from itertools import product
from collections import Counter

def T(p):
    if p[0] == "0":
        return p[1:]
    return p[3:] * (int(p[1:3], 2) + 2) if len(p) >= 3 else ""

best = {}
for length in range(1, 10):
    for bits in product("01", repeat=length):
        p = "".join(bits)
        best.setdefault(T(p), p)      # keep the first, hence a shortest

for x in ("01010101", "01100110", "01101001"):
    print(x, best[x], len(best[x]))
print(Counter(len(best["".join(b)]) for b in product("01", repeat=8)))
```

```output
01010101 11001 5
01100110 1000110 7
01101001 001101001 9
Counter({9: 240, 7: 12, 5: 4})
```

By hand: `01010101` is `01` four times, so `rr` is `10` and the program has $1 + 2 + 2 = 5$ bits. `01100110` is a block of four written twice, which costs $1 + 2 + 4 = 7$. The third string has no repetition that $T$ can use, and costs $8 + 1 = 9$. Of the 256 strings of 8 bits, 16 are compressed by $T$, and 240 end up one bit longer than they were.

![The 256 strings of eight bits, one per cell, with the first half choosing the row and the second half the column. The number in a cell is the toy complexity when it is below 9. Only the sixteen strings made of two equal halves can be shortened, and four of them more than the others.](../../../figures/information-theory/information-and-entropy/toy-complexity.svg)

## Most strings cannot be compressed

The toy machine is weak, but no machine can do much better on the average string. There are $2^0 + 2^1 + \dots + 2^{n-k-1} = 2^{n-k} - 1$ programs shorter than $n - k$ bits, and each prints at most one string. So of the $2^n$ strings of length $n$, fewer than

$$
\frac{2^{n-k}}{2^n} = 2^{-k}
$$

in proportion have $K(x) < n - k$. Fewer than one in a thousand can be shortened by more than 10 bits. With $k = 0$ the count is $2^n - 1$ programs for $2^n$ strings: for every $n$ at least one string has $K(x) \ge n$. Such a string is called **incompressible**, and this is taken as the definition of a random finite string. It has no pattern that a program could exploit, since any such pattern would give a shorter description.

A string of coin tosses is thus nearly incompressible with high probability. The converse direction is where intuition fails. The first million binary digits of $\pi$ look irregular, but a short program computes them, so their complexity is tiny. The same is true of the output of a pseudorandom generator started from a short seed.

## No program computes K

**Theorem.** There is no program that, given $x$, returns $K(x)$.

*Proof.* Suppose there is one. Then the following procedure works for every number $L$: go through all strings in order of length, compute the complexity of each, and print the first with $K(x) \ge L$. It always stops, because incompressible strings exist at every length. Written as a program, it consists of a fixed part of $c$ bits, which includes the supposed program for $K$, and the number $L$ in binary, about $\log_2 L$ bits. So it prints a string of complexity at least $L$ and has itself a length of about $c + \log_2 L$. For large $L$ this is less than $L$, a contradiction. $\square$

With an invented value $c = 1000$, take $L = 1024$. In binary $L$ has 11 digits, and a program of 1011 bits would print a string that no program shorter than 1024 bits prints. This is a precise form of Berry's paradox, "the smallest number that cannot be described in fewer than twenty words", a phrase that has just described it.

The obstacle is the [halting problem](../../theory-of-computation/computability/halting-problem.md). To find $K(x)$ one would run every program up to length $|x| + c$ and see which ones print $x$. Some of them run for ever, and no method recognises all of these. If halting could be decided, those programs could be skipped and $K$ would be computable.

What can be done is to approach $K(x)$ from above. Run all programs in parallel, a step of each in turn with new ones joining in, and record the shortest that has printed $x$ so far. The record decreases to $K(x)$ and reaches it, but nothing ever announces that it has been reached. Every compression program supplies an upper bound of this kind: the compressed file, plus the fixed length of the decompressor. A failure to compress proves nothing.

Chaitin drew a consequence for mathematics. A formal theory whose proofs can be checked by a program, and which proves no false statement of this kind, can prove "$K(x) > L$" only for $L$ below some constant. Otherwise a program could search through the proofs for large $L$, print the first $x$ found, and give the same contradiction. So $K(x) > L$ is true for all but finitely many strings and provable for none, once $L$ is large.

## Relation to entropy

Let a string of $n$ bits contain $k$ ones. It can be described by $n$, $k$ and its position in the list of all strings with these values, which has $\binom{n}{k}$ entries. Entropy bounds this number. If bits are drawn with $P(1) = k/n$, each string in the list has probability $2^{-nH(k/n)}$, where $H$ is the binary entropy function, and the probabilities add up to at most 1. So $\binom nk \le 2^{nH(k/n)}$ and

$$
K(x) \le n\,H\!\left(\tfrac kn\right) + O(\log n) .
$$

For $n = 1000$ and $k = 100$ the position takes 465 bits, against $1000 \times 0.469 = 469$ from the entropy.

In the other direction, strings drawn from a source cannot be much simpler on average. Put before each shortest program its own length, in a form that marks its end. This costs $O(\log n)$ bits and gives a code for the strings of length $n$ in which no codeword is the beginning of another. The mean length of such a code is at least the entropy, as the page on [prefix codes](../source-coding/prefix-codes.md) proves. So for $n$ independent bits with $P(1) = p$, the mean of $K(x)/n$ tends to $H(p)$. Entropy is the typical complexity per symbol. For a single string the two may be far apart: `0101...01` has as many ones as zeros, and almost no complexity.

## Common mistakes

- **Saying that a string is random because it looks so.** Complexity can be bounded from above by exhibiting a program. For a long string no such simple evidence bounds it from below.
- **Forgetting the constant.** A decompressor with the string built in "compresses" it to one bit. The constant is honest only when the machine is fixed first.
- **Counting the running time.** $K$ ignores it. The shortest program may be hopelessly slow.
- **Taking complexity for value.** Random noise has the highest complexity and no structure at all.

## Where this leads

The definition was found independently in the 1960s by Solomonoff, Kolmogorov and Chaitin. Practical compressors, treated in the pages on source coding, look for limited kinds of pattern that can be found quickly. Kolmogorov complexity marks the limit for all of them at once, and shows that this limit cannot be computed.

---
id: theory-of-computation/computational-complexity/communication-complexity
title: Communication complexity
summary: How many bits two parties must exchange to compute a function of both their inputs, with exact lower bounds and the large saving that randomness can bring.
prerequisites: [algorithms-and-data-structures/design-techniques/randomised-algorithms]
tags: [computational-complexity, communication, lower-bounds]
aliases: [complessità di comunicazione, complessità della comunicazione]
references:
  - title: "Communication complexity"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Communication_complexity
    license: CC-BY-SA-4.0
    note: Checked the definition, rectangles, the rank bound, randomised equality, Newman's theorem and the origin of the model.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two people each hold a long file and want to know whether the files are identical. One can send the whole file to the other, but is that necessary? The question ignores computing time and counts only the bits that travel. This makes it simple enough to answer exactly, which is rare in complexity theory: comparing two files with certainty costs as much as sending one of them, while accepting a tiny probability of error brings the cost down to a few dozen bits. Lower bounds on communication then turn into lower bounds on memory and time in settings where nobody seems to be communicating at all.

## The model

Alice holds $x$ and Bob holds $y$, each a string of $n$ bits. They want the value of a known function $f(x,y)\in\{0,1\}$. They agree in advance on a **protocol**, which says who speaks next and what bit is sent, depending on the bits sent so far and on the speaker's own input. When the protocol stops, the exchanged bits, called the **transcript**, must determine $f(x,y)$, so that both parties know the answer. Each party may compute for as long as it likes, free of charge.

The **deterministic communication complexity** $D(f)$ is the number of bits exchanged by the best protocol on its worst input pair. Andrew Yao introduced the model in 1979. Some authors ask that only one party learn the answer; this changes $D(f)$ by at most one bit, since that party can send it to the other.

One bound holds for every function: Alice sends $x$, Bob computes $f(x,y)$ and replies with it. So $D(f)\le n+1$. The interesting question is which functions allow something better. Parity of all $2n$ bits does: Alice sends the parity of $x$, Bob replies with the total parity, and two bits suffice.

## Transcripts are rectangles

Write $f$ as a table with a row for each $x$ and a column for each $y$. A **rectangle** is a set $A\times B$ of cells, where $A$ is a set of rows and $B$ a set of columns, not necessarily adjacent.

**Lemma.** The input pairs that lead to one given transcript form a rectangle.

*Proof.* At the start all pairs are possible, and this is a rectangle. Suppose that after some bits the possible pairs are $A\times B$ and that it is Alice's turn. Her bit depends on $x$ and on the bits already sent, so it splits $A$ into two parts $A_0$ and $A_1$, and the possible pairs become $A_0\times B$ or $A_1\times B$. When Bob speaks, $B$ is split in the same way. $\blacksquare$

The transcript determines the answer, so $f$ is constant on each of these rectangles. A protocol that exchanges at most $c$ bits has at most $2^c$ complete transcripts. Therefore, if the table cannot be cut into fewer than $r$ rectangles of constant value, then $D(f)\ge\log_2 r$.

![Equality on two-bit inputs. The protocol sends Alice's high bit, Bob's verdict on it and, if the high bits agree, does the same for the low bit. Its ten transcripts cut the table into ten rectangles, and no rectangle contains two of the ones on the diagonal.](../../../figures/theory-of-computation/computational-complexity/equality-rectangles.svg)

## Equality needs n + 1 bits

Let $\text{EQ}(x,y)=1$ when $x=y$ and $0$ otherwise.

**Theorem.** $D(\text{EQ})=n+1$.

*Proof.* Suppose $(x,x)$ and $(z,z)$, with $x\ne z$, had the same transcript. By the lemma that transcript's rectangle also contains the mixed pair $(x,z)$. But $\text{EQ}(x,z)=0$ while $\text{EQ}(x,x)=1$, a contradiction. So the $2^n$ diagonal pairs need $2^n$ different transcripts. At least one more is needed for the pairs with answer $0$. More than $2^n$ transcripts require more than $n$ bits in the worst case, so $D(\text{EQ})\ge n+1$, and the general protocol above achieves it. $\blacksquare$

The set of diagonal pairs is called a **fooling set**: a set of inputs with the same answer such that mixing any two of them produces, in at least one of the two ways, a pair with the other answer.

For $n=2$ the table has four ones, so at least five transcripts and three bits are needed. The protocol in the figure uses four bits when the high bits agree, one more than the best worst case, but it stops after two bits when they differ. If both inputs are uniformly random, half the pairs stop early and the average is $\tfrac12\cdot2+\tfrac12\cdot4=3$ bits. Worst case and average are different measures, and $D$ is the first.

## Set disjointness

Let $x$ and $y$ describe two subsets $S$ and $T$ of $\{1,\dots,n\}$, and let the answer be $1$ when they have no common element. The $2^n$ pairs formed by a set and its complement all have answer $1$. Take two different sets $S$ and $S'$. One of them contains an element missing from the other; say $S$ contains $i$ and $S'$ does not. Then $i$ belongs to the complement of $S'$, so $S$ and the complement of $S'$ intersect and the mixed pair has answer $0$. This is a fooling set of size $2^n$, and as before some pair has answer $0$, so disjointness also has complexity $n+1$.

A third technique uses algebra. A rectangle of ones is a table of rank one, and the whole table is the sum of its rectangles of ones. Hence the number of rectangles is at least the rank, and $D(f)\ge\log_2\operatorname{rank}(f)$. For equality the table is the identity matrix, of rank $2^n$. Whether $D(f)$ is always at most a fixed power of $\log_2\operatorname{rank}(f)$ is the open log-rank conjecture.

## Randomness makes equality cheap

Now let the parties toss coins and accept a small probability of error for every input pair. Read $x$ and $y$ as integers below $2^n$. Alice picks a prime $p$ at random from the first $N$ primes and sends $p$ together with $x \bmod p$. Bob answers "equal" if $y\bmod p$ is the same.

If $x=y$ the answer is right. If $x\ne y$, it is wrong only when $p$ divides $|x-y|$. That number is positive and less than $2^n$. A number with $k$ distinct prime factors is at least $2^k$, so it has at most $n-1$ of them, and

$$
P(\text{error}) \le \frac{n-1}{N}
$$

For files of $n=1000$ bits, take the $82\,025$ primes below $2^{20}$. The error is at most $999/82\,025\approx1.2\%$, and the message has $20+20$ bits instead of $1000$. Three independent rounds bring the error below $2\times10^{-6}$ with $120$ bits from Alice. In general, choosing $N$ proportional to $n$ gives $O(\log n)$ bits.

The program measures the exact worst case for $n=10$ with the first $100$ primes.

```python
primes = [p for p in range(2, 542) if all(p % q for q in range(2, p))]
n = 10
bad = {d: sum(d % p == 0 for p in primes) for d in range(1, 2**n)}
worst = max(bad, key=bad.get)
print(len(primes), "primes; worst difference", worst)
print("error", bad[worst] / len(primes), "bound", (n - 1) / len(primes))
```

```output
100 primes; worst difference 210
error 0.04 bound 0.09
```

The worst difference is $210=2\cdot3\cdot5\cdot7$. The gap from the bound comes from replacing every prime factor by $2$.

If the coins are public, seen by both, equality is cheaper still. For a shared random string $r$, Alice sends the parity of the positions where both $x$ and $r$ have a one. If $x\ne y$ the corresponding parity of $y$ differs with probability $\tfrac12$, so a constant number of repetitions gives a constant error, whatever $n$ is. Newman's theorem says that public coins can be replaced by private ones at an extra cost of $O(\log n)$ bits and a slightly larger error. Randomness does not help every function: for disjointness a number of bits proportional to $n$ is still required when the error must stay below a fixed constant smaller than $\tfrac12$. Both results are quoted here without proof.

## From communication to memory

Suppose a program reads a stream of numbers from $1$ to $n$ once and must report, with certainty, whether any number occurs twice. Alice could run it on the elements of $S$ and send Bob the contents of its memory; Bob would continue the run on the elements of $T$. A repetition occurs exactly when the sets intersect. If the memory has $s$ bits, this decides disjointness with $s$ bits plus one for the reply, so $s+1\ge n+1$: the program needs at least $n$ bits. Keeping one bit per possible number, plus one to record that a repetition was found, is therefore optimal to within one bit. The argument needs no assumption about how the program works.

## Common mistakes

- **Counting computation.** The parties have unlimited power. A small $D(f)$ does not make $f$ easy to compute.
- **Drawing only solid blocks.** The rows and columns of a rectangle need not be neighbours in the table.
- **Averaging the error over the inputs.** The fingerprint is good for every pair, with probability taken over the coins. A fixed prime would fail for some pairs every time.
- **Reading a fooling set as the exact answer.** It gives a lower bound, which can be far from the truth for other functions.

## Connections

The protocol for equality is a Monte Carlo method from [randomised algorithms](../../algorithms-and-data-structures/design-techniques/randomised-algorithms.md), and repetition reduces its error in the way explained there. Unlike the bounds of [time and space complexity](time-and-space-complexity.md) for general problems, the ones here are proved without unproven assumptions, because the model restricts access to the input rather than computing power.

---
id: algorithms-and-data-structures/design-techniques/randomised-algorithms
title: Randomised algorithms
summary: Algorithms that toss coins, either always right and usually fast or always fast and usually right.
prerequisites: [algorithms-and-data-structures/searching-and-sorting/quicksort]
tags: [algorithms, randomised-algorithms, probability]
aliases: [algoritmi probabilistici, algoritmi randomizzati, algoritmi Las Vegas e Monte Carlo]
references:
  - title: "Primality tests"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/primality_tests.md
    license: CC-BY-SA-4.0
    note: Checked the one-sided error of the Miller-Rabin test, the bound of 1/4 on lying bases and the use of repetition.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A deterministic algorithm does the same thing each time it meets the same input. Whoever knows the algorithm can therefore look for the input on which it does worst, and sometimes that input turns up by itself, like the sorted array that ruins a naive [quicksort](../searching-and-sorting/quicksort.md). A randomised algorithm tosses coins while it runs and lets the results influence its choices. No single input is now bad every time: on each input there are lucky and unlucky runs, and the analysis shows that the unlucky ones are rare. The luck may affect either the running time or the answer, and this gives two kinds of algorithm.

## Las Vegas and Monte Carlo

A **Las Vegas** algorithm returns a correct answer whenever it stops, and its running time is a random variable. It is judged by its *expected* time on the worst input. Quicksort with random pivots is the standard example: the output is always sorted, and for each input of $n$ distinct elements the expected number of comparisons is about $1.39\, n\log_2 n$ for large $n$.

A **Monte Carlo** algorithm has a guaranteed bound on its running time, but its answer may be wrong. It is judged by the probability of error on the worst input.

In both definitions the input is fixed first, by an adversary if you like, and the probability is taken over the coin tosses only. Nothing is assumed about which inputs are likely. We also assume that the tosses are independent and that the adversary cannot predict them.

![Panel (a): the exact distribution of the number of comparisons made by quicksort with random pivots on 8 distinct elements; most of the probability lies near the mean of 16.9, although values up to 28 occur. Panel (b): a wrong matrix product tested with each vector r of zeros and ones; two of the four equally likely vectors reveal the error.](../../../figures/algorithms-and-data-structures/design-techniques/randomised-two-kinds.svg)

## A small case: looking for a one

An array of even length $n$ contains $n/2$ ones and $n/2$ zeros, in unknown order. Find a position that holds a one.

A deterministic algorithm looks at positions in an order that depends only on what it has seen. The adversary can answer "zero" to the first $n/2 - 1$ probes. One zero is then still hidden among the other $n/2 + 1$ positions, so one more probe is needed; if it gives zero too, all the positions left hold ones. That makes $n/2$ probes in the worst case.

Now probe positions chosen uniformly at random, with repetition allowed. Each probe succeeds with probability $\tfrac12$, whatever the arrangement. If $E$ is the expected number of probes, the first probe is always made, and with probability $\tfrac12$ we are back at the beginning, so $E = 1 + \tfrac12 E$ and $E = 2$. For $n = 1000$ that is 2 on average, against 500 in the worst case. This is a Las Vegas algorithm.

Stop instead after 10 probes and report failure if they all gave zero. This is a Monte Carlo algorithm: at most 10 probes, and a failure probability of $2^{-10} \approx 0.001$, for every $n$.

## Checking a matrix product

Given three $n \times n$ integer matrices, is $AB = C$? Computing $AB$ by the definition takes $n^3$ multiplications. Freivalds' algorithm avoids computing it. Choose a column vector $r$ whose $n$ entries are independent fair coin tosses, 0 or 1, and compare $A(Br)$ with $Cr$. The brackets matter: three products of a matrix by a vector cost $3n^2$ multiplications. If the two vectors differ, answer "different", otherwise "equal".

If $AB = C$, the answer is "equal" for every $r$.

**Theorem.** If $AB \neq C$, the probability that $A(Br) = Cr$ is at most $\tfrac12$.

*Proof.* Let $D = AB - C$, and choose an entry $d_{ij} \neq 0$. The test is passed only if $Dr = 0$, and in particular only if row $i$ gives

$$
d_{ij} r_j + \sum_{k \neq j} d_{ik} r_k = 0 .
$$

Imagine that all the entries of $r$ except $r_j$ have been tossed. The sum is then a fixed number. The two possible values of $r_j$ give two different left-hand sides, since $d_{ij} \neq 0$, so at most one of them is zero. Hence the last toss makes the equation true with probability at most $\tfrac12$, whatever the others were. $\blacksquare$

**By hand.** Take the matrices

$$
A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}, \quad
B = \begin{pmatrix} 2 & 0 \\ 1 & 2 \end{pmatrix}, \quad
C = \begin{pmatrix} 4 & 4 \\ 9 & 9 \end{pmatrix}.
$$

With $r = (1, 0)$ we get $Br = (2, 1)$ and $A(Br) = (4, 10)$, while $Cr = (4, 9)$: the error is found. With $r = (1, 1)$ we get $Br = (2, 3)$ and $A(Br) = (8, 18)$, equal to $Cr$. The true second row is $(10, 8)$, and the errors $+1$ and $-1$ cancel. The vector $(0, 0)$ never reveals anything. Panel (b) lists all four cases; exactly half of them miss the error, so the bound $\tfrac12$ cannot be improved in general.

## Repeating to reduce the error

Freivalds' algorithm has **one-sided error**. The answer "different" comes with proof, a vector on which the two sides disagree. The answer "equal" is the one that may be wrong. So repeat the test with fresh tosses, and answer "different" as soon as one round says so. An error requires all $k$ independent rounds to miss, which has probability at most $2^{-k}$.

```python
import random

def times(M, v):
    return [sum(a * b for a, b in zip(row, v)) for row in M]

def probably_equal(A, B, C, rounds):
    for _ in range(rounds):
        r = [random.randint(0, 1) for _ in C]
        if times(A, times(B, r)) != times(C, r):
            return False                  # certainly different
    return True                           # wrong with probability <= 2**-rounds

A, B = [[1, 2], [3, 4]], [[2, 0], [1, 2]]
print(probably_equal(A, B, [[4, 4], [10, 8]], 20))
print(probably_equal(A, B, [[4, 4], [9, 9]], 100))
```

```output
True
False
```

The first line is certain to be printed. The second fails to appear with probability $2^{-100}$, which nobody will ever see happen. For $n = 1000$, twenty rounds cost $20 \cdot 3n^2 = 6 \times 10^7$ multiplications instead of $10^9$, with an error probability below one in a million. The Miller-Rabin test for prime numbers has the same form: "composite" is certain, and an odd composite number survives a round with probability at most $\tfrac14$.

If both answers may be wrong, each with probability at most $p < \tfrac12$, take a **majority vote**. With $p = \tfrac14$, three runs give a wrong majority with probability at most

$$
3 \cdot \left(\tfrac14\right)^2 \cdot \tfrac34 + \left(\tfrac14\right)^3 = \tfrac{10}{64} \approx 0.156 .
$$

With more runs the error falls exponentially, as long as $p$ is a constant below $\tfrac12$. At $p = \tfrac12$ the answers are coin tosses, and voting is useless.

## From one kind to the other

**Las Vegas to Monte Carlo.** Let the expected time be at most $T$ on inputs of some size. By Markov's inequality, a non-negative random variable is at least $2T$ with probability at most $\tfrac12$: otherwise those runs alone would push the mean above $T$. So stop the algorithm after $2T$ steps and give up if it has not finished. With $k$ independent attempts the time is at most $2kT$, and all fail with probability at most $2^{-k}$.

**Monte Carlo to Las Vegas.** This direction needs a way to check answers. If a run takes time at most $T$, is correct with probability at least $p > 0$, and an answer can be verified in time $V$, then run, check, and repeat until the check succeeds. The expected number of runs is at most $1/p$, by the same equation as before: $E = 1 + (1-p)E$. The expected time is at most $(T + V)/p$. Without a fast check, no general method is known.

## Common mistakes

**Confusing random choices with random inputs.** Quicksort with a fixed pivot rule is fast on *random arrays*, which is a hope about the data. A randomised algorithm makes a promise about each input.

**Reusing the tosses.** Twenty rounds with the same $r$ are worth one round. The bound $2^{-k}$ comes from multiplying probabilities, and needs independence.

**Misreading the error bound.** "Error at most $2^{-20}$" means that a wrong $C$ passes with at most this probability. It is not the probability that a $C$ that has passed is wrong, which also depends on how often wrong matrices are submitted.

**Trusting a predictable generator.** `random` in Python is a deterministic generator started from a seed. It serves well for ordinary use, but someone who can predict its output can again prepare a bad input.

## Where this leads

The analysis of quicksort supplied the model: fix the input, and take expectations over the choices. Random choices are used in the same way to select the median, to choose hash functions, and to test large numbers for primality. The theory of computation asks how much the coins really add. The class BPP collects the problems solved in polynomial time with two-sided error at most $\tfrac13$, and whether it is larger than P is an open question.

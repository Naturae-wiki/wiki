---
id: discrete-mathematics/combinatorics/counting-with-generating-functions
title: Counting with generating functions
summary: Encoding a sequence as the coefficients of a power series, to count objects and solve recurrences.
prerequisites: [discrete-mathematics/combinatorics/recurrence-relations, discrete-mathematics/combinatorics/permutations-and-combinations]
tags: [combinatorics, generating-functions, recurrences]
aliases: [funzioni generatrici, funzione generatrice ordinaria, ordinary generating functions]
references:
  - title: "Generating function"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Generating_function
    license: CC-BY-SA-4.0
    note: Checked the formal reading of the series, the product as a convolution, and the link between rational series and linear recurrences.
  - title: "Catalan Numbers"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/catalan-numbers.md
    license: CC-BY-SA-4.0
    note: Checked the recurrence for bracket sequences, the first values and the closed form.
  - title: "Stars and bars"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/stars_and_bars.md
    license: CC-BY-SA-4.0
    note: Checked the number of ways to put n identical objects into k labelled boxes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Suppose you want to know in how many ways an amount can be paid with certain coins, for every amount at once. The answers form an infinite sequence. A generating function packs the whole sequence into a single algebraic object, a power series whose coefficient at $x^n$ is the $n$-th answer. The gain is that operations on counting problems become operations on series: joining two independent choices becomes a multiplication, and a recurrence becomes an equation that can be solved for the series. The variable $x$ does not stand for a quantity. It is a peg on which the $n$-th term hangs.

## Formal power series

The (ordinary) generating function of a sequence $a_0, a_1, a_2, \dots$ is

$$
A(x) = \sum_{n\ge 0} a_n x^n = a_0 + a_1 x + a_2 x^2 + \cdots .
$$

We treat it as a formal power series: a list of coefficients with rules for calculating. Two series are equal when all their coefficients agree. No value is substituted for $x$, so the question of convergence does not arise. Sums are taken term by term, and products follow from multiplying out and collecting equal powers:

$$
A(x)B(x) = \sum_{n\ge0} \Bigl(\sum_{i=0}^{n} a_i b_{n-i}\Bigr) x^n .
$$

Each coefficient of the product is a finite sum, so it is well defined. The sequence in the brackets is called the **convolution** of the two sequences.

The series $1, 1, 1, \dots$ is the most useful one. Multiplying it by $1 - x$ cancels everything except the first term, so

$$
\frac{1}{1-x} = 1 + x + x^2 + \cdots, \qquad
\frac{1}{1-cx} = \sum_{n\ge0} c^n x^n .
$$

The fraction means the inverse with respect to multiplication. A series has such an inverse exactly when its constant term is not zero: if $a_0 \ne 0$, the condition $AB = 1$ gives $b_0 = 1/a_0$ and then determines $b_1, b_2, \dots$ one after another, while if $a_0 = 0$ the product has constant term 0 and cannot be 1.

## Why products count combined choices

Let $a_i$ be the number of objects of one kind with size $i$, and $b_j$ the number of objects of another kind with size $j$. Take a pair, one object of each kind, and let its size be the sum of the two sizes. A pair of size $n$ has a first part of some size $i$ between 0 and $n$ and a second part of size $n - i$. By the product rule there are $a_i b_{n-i}$ such pairs for each $i$, and the cases do not overlap, so they add. The total is the coefficient of $x^n$ in $A(x)B(x)$.

This gives a dictionary. "Either one or the other", for disjoint kinds of objects, is a sum of series. "One and the other, independently, with sizes added" is a product.

As a check, distribute $n$ identical balls among $k$ labelled boxes. One box can hold any number of balls in one way each, so its series is $1/(1-x)$, and $k$ boxes give $1/(1-x)^k$. The stars and bars count of [combinations](permutations-and-combinations.md) says the answer is $\binom{n+k-1}{k-1}$. Hence

$$
\frac{1}{(1-x)^k} = \sum_{n\ge0}\binom{n+k-1}{k-1}x^n ,
$$

and for $k = 2$ the coefficients are $n + 1$: with two boxes, the first receives any number from 0 to $n$.

## Worked example: paying with coins

In how many ways can 10 be paid with coins of 1, 2 and 5, if only the number of coins of each kind matters? The coins of 2 contribute an amount $0, 2, 4, \dots$, each in one way, so their series is $1 + x^2 + x^4 + \dots = 1/(1-x^2)$. The three kinds are chosen independently and their amounts add, so the generating function is

$$
P(x) = \frac{1}{(1-x)(1-x^2)(1-x^5)} .
$$

The coefficients can be found one factor at a time. If $B(x) = A(x)/(1-x^m)$, then $B(x) = A(x) + x^m B(x)$, which says $b_n = a_n + b_{n-m}$, with $b_{n-m} = 0$ for $n < m$. In words: either no coin of value $m$ is used, or one is, and after removing it the amount $n - m$ remains.

![Number of ways to pay each amount from 0 to 10 as the kinds of coin are allowed one after another. In the last row the entry 10 is the sum of the entry above it and the entry five places to its left.](../../../figures/discrete-mathematics/combinatorics/coin-coefficients.svg)

Starting from a row of ones, the factor for the coin of 2 gives $1,1,2,2,3,3,4,4,5,5,6$, and the factor for the coin of 5 gives $1,1,2,2,3,4,5,6,7,8,10$. So 10 can be paid in 10 ways. A direct count agrees: with no coin of 5 there are 6 ways (0 to 5 coins of 2), with one there are 3 (0 to 2 coins of 2 for the remaining 5), and with two there is 1. The same computation is a short program.

```python
def ways(coins, limit):
    row = [1] + [0] * limit
    for m in coins:
        for n in range(m, limit + 1):
            row[n] += row[n - m]
    return row

print(ways([1, 2, 5], 10))
```

```output
[1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 10]
```

## Solving a recurrence

Take $h_n = 2h_{n-1} + n$ for $n \ge 1$, with $h_0 = 0$, whose first terms are $0, 1, 4, 11, 26$. Multiply the rule by $x^n$ and add over all $n \ge 1$. The left side becomes $H(x)$, because $h_0 = 0$. The first sum on the right is $2xH(x)$, since a factor $x$ shifts a sequence by one place. The second is $\sum n x^n = x/(1-x)^2$, the case $k = 2$ above, shifted. So

$$
H = 2xH + \frac{x}{(1-x)^2}
\quad\Longrightarrow\quad
H = \frac{x}{(1-x)^2(1-2x)} .
$$

Partial fractions split this into series that we know:

$$
H = \frac{2}{1-2x} - \frac{1}{1-x} - \frac{1}{(1-x)^2} .
$$

To verify the splitting, put the right side over the common denominator: the numerator is $2(1-x)^2 - (1-x)(1-2x) - (1-2x) = x$. Reading off coefficients, $h_n = 2\cdot 2^n - 1 - (n+1) = 2^{n+1} - n - 2$. For $n = 4$ this is $32 - 6 = 26$, as computed from the rule.

A [linear recurrence with constant coefficients](recurrence-relations.md) leads to a quotient of polynomials in this way, provided that any added term has such a quotient as its own series, as $n$ has. The denominator carries the characteristic equation: a factor $1 - rx$ corresponds to the root $r$. The added term $n$ needed no separate guess.

## Beyond linear recurrences: Catalan numbers

Let $C_n$ be the number of correct strings of $n$ pairs of brackets, such as `(())()` for $n = 3$. A non-empty correct string has the form `(A)B` with $A$ and $B$ correct, in exactly one way, since the first bracket has a unique partner. So $C_0 = 1$ and $C_n = \sum_{k=0}^{n-1} C_k C_{n-1-k}$ for $n \ge 1$. The sum is a convolution, and the recurrence becomes a quadratic equation:

$$
C(x) = 1 + x\,C(x)^2 .
$$

Set $S = 1 - 2xC$. Then $S^2 = 1 - 4x(C - xC^2) = 1 - 4x$. Differentiating term by term, which obeys the usual product rule, gives $2SS' = -4$, and multiplying by $S$ gives $(1-4x)S' = -2S$. Compare the coefficients of $x^n$: $(n+1)s_{n+1} - 4n s_n = -2s_n$. Since $s_{n+1} = -2C_n$, this yields for $n \ge 1$

$$
C_n = \frac{4n-2}{n+1}\,C_{n-1}, \qquad\text{and so}\qquad C_n = \frac{1}{n+1}\binom{2n}{n} .
$$

The closed form has the right value at $n = 0$ and satisfies the same rule, because $\binom{2n}{n}$ is $\frac{2n(2n-1)}{n^2} = \frac{4n-2}{n}$ times $\binom{2n-2}{n-1}$. The values are $1, 1, 2, 5, 14, 42$.

## Common mistakes

**Losing the first terms.** A recurrence valid for $n \ge 1$ must be summed from $n = 1$. The terms left out appear in the equation as separate constants; here they vanished only because $h_0 = 0$.

**Shifting the wrong way.** Multiplying by $x$ moves every term one place to the right: the coefficient of $x^n$ in $xA(x)$ is $a_{n-1}$.

**Using the product for ordered data.** The series $P(x)$ counts collections of coins. If the order of payment matters, 3 can be paid as $1+1+1$, $1+2$ or $2+1$, and the right series is $1/(1 - x - x^2 - x^5)$, the sum over the number of coins of $(x + x^2 + x^5)^j$.

**Counting labelled objects.** When the objects carry distinct labels, merging two of them also requires choosing which labels go where. The exponential generating function $\sum a_n x^n/n!$ absorbs the resulting binomial coefficients and is usually the better choice.

## Where this leads

The row by row computation of the coins is an instance of dynamic programming. Replacing the counts by probabilities gives a series for the distribution of a sum of independent random variables. The Catalan numbers return when binary trees are counted by their number of nodes, since a binary tree is empty or a root with a left and a right subtree, which is the decomposition `(A)B` in another form.

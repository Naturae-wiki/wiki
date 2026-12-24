---
id: discrete-mathematics/combinatorics/permutations-and-combinations
title: Permutations and combinations
summary: Counting ordered and unordered selections with the product rule, factorials and binomial coefficients.
prerequisites: [discrete-mathematics/logic-and-proof/sets-relations-and-functions]
tags: [combinatorics, counting, binomial-coefficients]
aliases: [permutazioni e combinazioni, disposizioni e combinazioni, coefficienti binomiali]
references:
  - title: "Binomial Coefficients"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/binomial-coefficients.md
    license: CC-BY-SA-4.0
    note: Checked the factorial formula, its derivation from ordered selections, Pascal's rule, symmetry and the row sum.
  - title: "Stars and bars"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/stars_and_bars.md
    license: CC-BY-SA-4.0
    note: Checked the count of unordered selections with repetition.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many counting questions ask in how many ways some objects can be picked from a larger collection. Before any formula applies, two questions need an answer. Does the order of the picks matter? Can the same object be picked twice? A four-digit PIN is ordered and allows repeats; a podium of three runners is ordered and does not; a committee of three people is neither ordered nor repeated. The formulas on this page all come from one idea, that independent stages multiply, and from one correction, that an outcome counted several times must be divided out.

## The product rule

Suppose an object is built in $k$ stages, and stage $i$ offers $m_i$ options whatever was chosen before. If different sequences of choices give different objects, then the number of objects is

$$
m_1 m_2 \cdots m_k .
$$

For two stages this is the size of a Cartesian product, one of the operations on [sets](../logic-and-proof/sets-relations-and-functions.md): the pairs $(a, b)$ with $m_1$ values of $a$ and $m_2$ values of $b$ fill a table with $m_1$ rows and $m_2$ columns. Each further stage multiplies the count again. The options themselves may depend on earlier choices; what must stay fixed is how many there are.

With repetition allowed, a sequence of $k$ picks from $n$ objects has $n$ options at every stage, so there are $n^k$ sequences. There are $10^4 = 10000$ four-digit PINs and $2^8 = 256$ possible values of a byte.

The companion of the product rule is the sum rule. If the objects split into cases that do not overlap, the counts of the cases add. Cases that do overlap need the correction described in [inclusion-exclusion](inclusion-exclusion-and-pigeonhole.md).

## Ordered selections without repetition

Now pick $k$ different objects from $n$, in order. The first pick has $n$ options, the second has $n-1$ because one object is gone, and the $k$-th has $n-k+1$. For $0 \le k \le n$ the product rule gives

$$
P(n, k) = n(n-1)\cdots(n-k+1) = \frac{n!}{(n-k)!} ,
$$

where $n! = 1 \cdot 2 \cdots n$ and $0! = 1$. These arrangements are often called $k$-permutations. In the special case $k = n$ every object is used, and there are $n!$ permutations of the whole set. The convention $0! = 1$ makes the formula right in that case, and it agrees with the fact that an empty list can be ordered in one way.

In terms of functions, $n^k$ counts all functions from a set of $k$ elements to a set of $n$ elements, $P(n,k)$ counts the injective ones, and $n!$ counts the bijections of an $n$-element set with itself.

## Unordered selections

A combination is a subset: only membership counts. Write $\binom{n}{k}$, read "$n$ choose $k$", for the number of $k$-element subsets of an $n$-element set. To find it, count the ordered selections in a second way. First choose the subset, in $\binom{n}{k}$ ways, then put its $k$ elements in order, in $k!$ ways. Every ordered selection arises exactly once in this manner, so $P(n,k) = \binom{n}{k}\,k!$ and

$$
\binom{n}{k} = \frac{P(n,k)}{k!} = \frac{n!}{k!\,(n-k)!} .
$$

The division is legitimate because every subset is counted the same number of times, $k!$. When $k > n$ no subset exists and the binomial coefficient is defined to be $0$.

![The 24 ordered selections of three letters out of A, B, C and D. Each column holds the 3! = 6 orderings of one subset, so there are 24 / 6 = 4 subsets.](../../../figures/discrete-mathematics/combinatorics/arrangements-and-selections.svg)

The figure shows the case $n = 4$, $k = 3$. There are $4 \cdot 3 \cdot 2 = 24$ ordered selections, in columns of $6$, hence $\binom{4}{3} = 4$ subsets. Each subset is also determined by the one letter it leaves out, which explains the small answer.

## Worked example: a committee

A group has 5 women and 4 men. How many committees of 3 people are there, and how many contain at least one man?

All committees: $\binom{9}{3} = \frac{9 \cdot 8 \cdot 7}{3 \cdot 2 \cdot 1} = \frac{504}{6} = 84$.

Committees without a man are chosen among the 5 women, and there are $\binom{5}{3} = 10$ of them. The other $84 - 10 = 74$ contain at least one man.

The same number comes from splitting by the number of men, choosing the men and then the women in each case:

$$
\binom{4}{1}\binom{5}{2} + \binom{4}{2}\binom{5}{1} + \binom{4}{3}\binom{5}{0} = 40 + 30 + 4 = 74 .
$$

If the three members take distinct posts, such as chair, secretary and treasurer, order matters again and the number of all committees with posts is $P(9,3) = 504$.

## Identities worth knowing

**Symmetry.** $\binom{n}{k} = \binom{n}{n-k}$, because choosing the $k$ elements to keep is the same as choosing the $n-k$ to discard.

**Pascal's rule.** For $1 \le k \le n$,

$$
\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k} .
$$

Fix one element $x$ of the set. The subsets that contain $x$ are completed by $k-1$ of the other $n-1$ elements; those that avoid $x$ take all $k$ from the other $n-1$. The two cases do not overlap, so they add. For example $\binom{5}{2} = \binom{4}{1} + \binom{4}{2} = 4 + 6 = 10$.

**The binomial theorem.** For a non-negative integer $n$,

$$
(x+y)^n = \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k} .
$$

Expanding the product of $n$ factors $(x+y)$ means picking $x$ or $y$ from each factor. The term $x^k y^{n-k}$ appears once for each choice of the $k$ factors that supply $x$. Setting $x = y = 1$ gives $\sum_k \binom{n}{k} = 2^n$, which is the number of all subsets, as it should be: each element is either in or out.

## Unordered selections with repetition

The remaining case is an unordered selection in which objects may repeat, such as 3 scoops of ice cream from 4 flavours. Only the number of scoops of each flavour matters. Draw the scoops as stars and separate the flavours by bars: `**||*|` means two of the first flavour, none of the second, one of the third and none of the fourth. Every row of $k$ stars and $n-1$ bars describes one selection and every selection gives one row, so the count is the number of ways to place the $k$ stars among $n+k-1$ positions, for $n \ge 1$:

$$
\binom{n+k-1}{k} .
$$

Here it is $\binom{6}{3} = 20$. A check by cases agrees: 4 selections with one flavour, $4 \cdot 3 = 12$ with two scoops of one flavour and one of another, and $\binom{4}{3} = 4$ with three different flavours, for a total of $20$.

| Picks of $k$ from $n$ | Ordered | Unordered |
|---|---|---|
| With repetition | $n^k$ | $\binom{n+k-1}{k}$ |
| Without repetition | $\frac{n!}{(n-k)!}$ | $\binom{n}{k}$ |

## Common mistakes

Dividing $n^k$ by $k!$ does not count unordered selections with repetition. A selection such as AAB has 3 orderings and AAA has only one, so the overcount is not uniform and no single divisor works. In the example above $4^3/3!$ is not even an integer.

Another trap is to fix a requirement first and then fill the rest freely. For "at least one man" one might choose a man in 4 ways and then any 2 of the remaining 8 people in 28 ways, which gives $112$, more than the 84 committees that exist. A committee with two men was counted twice, once for each man who could have been the first choice.

Finally, a combination lock is opened by an ordered sequence, so in this vocabulary its codes are not combinations. Ask whether swapping two picks gives a different outcome, and do not rely on the everyday word.

## Where this leads

Equally likely outcomes turn these counts into probabilities. Pascal's rule is a first example of a [recurrence relation](recurrence-relations.md), and the coefficients $\binom{n}{k}$ return in counting with generating functions, in the analysis of algorithms that examine all subsets or orderings, and in the binomial distribution.

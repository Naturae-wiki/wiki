---
id: discrete-mathematics/combinatorics/inclusion-exclusion-and-pigeonhole
title: Inclusion-exclusion and the pigeonhole principle
summary: Counting a union by correcting for overlaps, and the principle that more objects than boxes forces a shared box.
prerequisites: [discrete-mathematics/combinatorics/permutations-and-combinations]
tags: [combinatorics, counting, proof-techniques]
aliases: [principio di inclusione-esclusione, principio dei cassetti, principio della piccionaia]
references:
  - title: "The Inclusion-Exclusion Principle"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/inclusion-exclusion.md
    license: CC-BY-SA-4.0
    note: Checked the general formula, the proof by counting one element, and the derangement count with its limit n!/e.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Adding the sizes of two sets counts their common elements twice. Inclusion-exclusion repairs such double counting in a systematic way, however many sets overlap, and gives the exact size of a union. The pigeonhole principle goes in another direction: it does not count anything exactly, but it shows that when there are more objects than places, some place must hold at least two. One is a tool for computing, the other for proving that something exists. Both apply to finite sets, and every set on this page is finite.

## Two and three sets

For two sets,

$$
|A \cup B| = |A| + |B| - |A \cap B| ,
$$

because an element of both sets is counted once in $|A|$ and once in $|B|$, and one of the two counts must be removed. For three sets,

$$
|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C| .
$$

The last term is there because an element of all three sets is added three times and then subtracted three times, once for each pair. Without the correction it would not be counted at all.

## Worked example: multiples of 2, 3 or 5

How many of the integers from 1 to 30 are divisible by at least one of 2, 3 and 5? Let $A$, $B$, $C$ be the sets of multiples of 2, 3 and 5 in that range. Up to 30 there are $\lfloor 30/d \rfloor$ multiples of $d$, so $|A| = 15$, $|B| = 10$ and $|C| = 6$. A number divisible by two different primes is divisible by their product, so the pairs are counted by the multiples of 6, 10 and 15: $|A \cap B| = 5$, $|A \cap C| = 3$ and $|B \cap C| = 2$. All three divide only the multiples of 30, so $|A \cap B \cap C| = 1$. Then

$$
|A \cup B \cup C| = 15 + 10 + 6 - 5 - 3 - 2 + 1 = 22 .
$$

![The integers from 1 to 30 placed in three circles: multiples of 2, of 3 and of 5. The seven inner regions hold 8, 4, 2, 4, 2, 1 and 1 numbers, 22 in all, and the 8 numbers outside have no factor 2, 3 or 5.](../../../figures/discrete-mathematics/combinatorics/inclusion-exclusion-venn.svg)

The figure lets us check the result by listing. The number 30 lies in all three circles, 6 in exactly two, and 2 in one, and the formula counts each of them once: 30 contributes $3 - 3 + 1$, 6 contributes $2 - 1$ and 2 contributes $1$. The $30 - 22 = 8$ numbers outside are those that share no prime factor with 30.

## The general formula

For sets $A_1, \dots, A_n$, add the sizes of all intersections of an odd number of sets and subtract those of an even number:

$$
\left| \bigcup_{i=1}^{n} A_i \right| = \sum_{\emptyset \ne J \subseteq \{1,\dots,n\}} (-1)^{|J|-1} \left| \bigcap_{j \in J} A_j \right| .
$$

To prove it, take one element $x$ of the union and see how much it contributes to the right-hand side. Suppose $x$ belongs to exactly $k \ge 1$ of the sets. It lies in the intersection over $J$ precisely when $J$ is chosen among those $k$ indices, and there are $\binom{k}{r}$ such choices with $r$ elements. Its total contribution is therefore

$$
\sum_{r=1}^{k} (-1)^{r-1} \binom{k}{r} = 1 - \sum_{r=0}^{k} (-1)^{r} \binom{k}{r} = 1 - (1-1)^k = 1 ,
$$

using the binomial theorem from the page on [permutations and combinations](permutations-and-combinations.md). An element outside the union contributes $0$. Every element of the union is counted exactly once, which is the claim.

The sum has $2^n - 1$ terms, so for many sets it is practical mainly when most intersections are empty or when, as in the next section, intersections of the same number of sets have the same size.

## Derangements

In how many ways can $n$ letters go into $n$ addressed envelopes, one in each, so that none is in the right one? Such a permutation without fixed points is called a derangement. Let $A_i$ be the set of permutations in which letter $i$ is right. If $r$ given letters are right, the others can be arranged in $(n-r)!$ ways, and there are $\binom{n}{r}$ choices of the $r$ letters. Together these intersections contribute $\binom{n}{r}(n-r)! = n!/r!$. Subtracting the union from all $n!$ permutations leaves

$$
D_n = n! \sum_{r=0}^{n} \frac{(-1)^r}{r!} .
$$

For $n = 4$ this is $24 - 24 + 12 - 4 + 1 = 9$. For large $n$ the sum tends to $e^{-1}$, so the fraction of permutations that are derangements approaches $1/e \approx 0.368$. Already for $n = 4$ it is $9/24 = 0.375$.

## The pigeonhole principle

If $n$ objects are put into $m$ boxes, with $m \ge 1$ and $n > m$, then at least one box contains two or more objects. The reason is a count: if every box held at most one object, there would be at most $m$ objects. More generally, some box contains at least

$$
\left\lceil \frac{n}{m} \right\rceil
$$

objects. Suppose instead that every box held at most $\lceil n/m \rceil - 1$. This integer is strictly less than $n/m$, so the total would be less than $m \cdot n/m = n$, a contradiction. In the language of functions, no function from a set of $n$ elements to a set of $m < n$ elements is injective.

Among 13 people, two were born in the same month. Among 100 people, some month is shared by at least $\lceil 100/12 \rceil = 9$ of them. The bound cannot be improved in general, since 100 people can be spread with 9 in four of the months and 8 in the other eight.

## Choosing the boxes

The principle itself is obvious; the work lies in choosing boxes so that sharing one means something. Take any 6 different integers from 1 to 10. Two of them add up to 11. For the proof, let the boxes be the 5 pairs $\{1,10\}, \{2,9\}, \{3,8\}, \{4,7\}, \{5,6\}$. Six integers in five boxes put two in the same box, and being different they are the two members of that pair. Five integers are not enough: $1, 2, 3, 4, 5$ have no pair with sum 11.

Two consequences matter in computing. A hash function that maps more possible keys than it has output values must send two keys to the same value, so collisions cannot be excluded by a clever design. A lossless compressor cannot shorten every file of $n$ bits, for $n \ge 1$: there are $2^n$ such files but only $1 + 2 + \dots + 2^{n-1} = 2^n - 1$ strings shorter than $n$ bits, including the empty one. Two files would get the same compressed form and could not both be recovered.

## Common mistakes

When inclusion-exclusion is used, the terms are whole intersections, not regions of the diagram. In the example $|A \cap B| = 5$ includes the number 30; using the 4 numbers divisible by 2 and 3 but not by 5 would give a wrong total. The product rule for divisibility also needs care: numbers divisible by both 4 and 6 are the multiples of their least common multiple 12, not of 24.

The pigeonhole principle says that a crowded box exists, but not which one it is. It also promises nothing about the other boxes, which may be empty. And it cannot be read backwards: with 5 objects in 10 boxes two may still share a box. In fact sharing becomes likely well before the boxes run out, which is the subject of the birthday problem in probability.

## Where this leads

The 8 numbers left outside the circles are the integers from 1 to 30 coprime to 30; the same computation for a general $n$ yields Euler's totient function in number theory. The formula also holds for probabilities of events in place of sizes. The pigeonhole principle returns in the study of hash tables, in the proof that some languages are not regular, and in limits on data compression.

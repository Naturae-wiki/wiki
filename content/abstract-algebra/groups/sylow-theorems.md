---
id: abstract-algebra/groups/sylow-theorems
title: "Sylow theorems"
summary: "Subgroups of prime power order exist, are conjugate, and their number is constrained, which limits the possible groups."
prerequisites: [abstract-algebra/groups/group-actions, algebra/group-theory/finite-groups]
tags: [group-theory, finite-groups, sylow]
aliases: [teoremi di Sylow, p-sottogruppo di Sylow]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "File tex/H113/sylow.tex: statement, proof by group actions in four steps, groups of order pq and pqr."
---

How much does the size of a finite group say about its structure? Lagrange's theorem gives restrictions: a subgroup must have an order dividing that of the group. It promises nothing, and indeed a group of order 12 may lack a subgroup of order 6. The Sylow theorems are the positive counterpart. For the largest power of a prime dividing the order, subgroups of that size do exist, they are all alike, and arithmetic limits how many there are. Often the number is forced to be one, and then the subgroup is normal and the group can be taken apart.

## Statement

Let $G$ be a finite group and $p$ a prime. Write $|G|=p^nm$ with $n\ge1$ and $p\nmid m$. A **$p$-group** is a finite group whose order is a power of $p$. A **Sylow $p$-subgroup** of $G$ is a subgroup of order $p^n$, the largest power of $p$ that Lagrange's theorem allows. Let $n_p$ be the number of them.

**Theorem (Sylow).**

1. $G$ has a Sylow $p$-subgroup.
2. If $P$ is a Sylow $p$-subgroup and $Q$ is any subgroup that is a $p$-group, then $Q\subseteq gPg^{-1}$ for some $g\in G$. In particular, any two Sylow $p$-subgroups are conjugate.
3. $n_p\equiv1\pmod p$ and $n_p$ divides $m$.

An immediate consequence is used constantly: **a Sylow $p$-subgroup $P$ is normal if and only if $n_p=1$.** Its conjugates $gPg^{-1}$ are precisely all the Sylow $p$-subgroups, by part 2, so there is one of them exactly when $gPg^{-1}=P$ for all $g$.

## Proof of existence

The proof of the three parts uses four [group actions](group-actions.md), one here and three in the next section. Let $X$ be the set of all subsets of $G$ with $p^n$ elements. Then
$$
|X|=\binom{p^nm}{p^n}=\prod_{i=0}^{p^n-1}\frac{p^nm-i}{p^n-i}.
$$
This is not divisible by $p$. The factor with $i=0$ is $m$. For $1\le i<p^n$, let $p^k$ be the largest power of $p$ dividing $i$; then $k<n$, so $p^k$ is also the largest power of $p$ dividing $p^nm-i$ and $p^n-i$. The powers of $p$ cancel in each factor.

Let $G$ act on $X$ by $g\cdot S=\{gs:s\in S\}$. The orbits partition $X$, so some orbit has size not divisible by $p$. Take $S$ in it and let $H$ be its stabiliser. Since $|G|=|\text{orbit}|\,|H|$ and $p$ does not divide the first factor, $p^n$ divides $|H|$.

On the other hand, $H$ sends $S$ into itself, so for a fixed $s\in S$ the elements $hs$ with $h\in H$ all lie in $S$. They are distinct by cancellation. Hence $|H|\le|S|=p^n$. Together, $|H|=p^n$. $\square$

## Proof of conjugacy and of the count

We use one fact about a $p$-group $Q$ acting on a finite set $Y$: each orbit has size dividing $|Q|$, hence size one or a multiple of $p$. So the number of points of $Y$ fixed by all of $Q$ is congruent to $|Y|$ modulo $p$.

**Conjugacy.** Let $Q$ act on the set of left cosets of $P$ by $q\cdot gP=qgP$. There are $m$ cosets and $p\nmid m$, so the number of fixed cosets is not zero modulo $p$, and at least one coset $gP$ is fixed. Then $qg\in gP$ for every $q\in Q$, which means $Q\subseteq gPg^{-1}$. If $Q$ is itself a Sylow $p$-subgroup, both sides have $p^n$ elements, so $Q=gPg^{-1}$. $\square$

**The congruence.** Let $P$ act by conjugation on the set of Sylow $p$-subgroups. The number of fixed points is congruent to $n_p$ modulo $p$, so it suffices to show that $P$ is the only one. Certainly $P$ is fixed. Suppose $Q$ is fixed: $xQx^{-1}=Q$ for all $x\in P$. Consider the normaliser $N(Q)=\{g\in G:gQg^{-1}=Q\}$, a subgroup containing both $P$ and $Q$. Its order divides $p^nm$ and is a multiple of $p^n$, so both are Sylow $p$-subgroups of $N(Q)$. By conjugacy inside $N(Q)$, $P=gQg^{-1}$ for some $g\in N(Q)$, and that is $Q$ by definition of the normaliser. So $Q=P$.

**The divisibility.** $G$ acts by conjugation on the Sylow $p$-subgroups with a single orbit, so $n_p$ divides $|G|=p^nm$. Since $n_p\equiv1\pmod p$, it is coprime to $p$, and therefore divides $m$. $\square$

## Example: the symmetric group on four letters

Here $24=2^3\cdot3$. For $p=3$ the theorem allows $n_3\in\{1,4\}$, the divisors of $8$ congruent to $1$ modulo $3$. There are eight 3-cycles, and each subgroup of order three contains two of them, so $n_3=8/2=4$. Call $P_i$ the subgroup of permutations that fix $i$ and rotate the other three letters.

For $p=2$ the theorem allows $n_2\in\{1,3\}$. The Sylow 2-subgroups have order $8$: they are the symmetry groups of a square whose corners are labelled $1,2,3,4$, and there are three essentially different labellings, according to which letter is opposite $1$. So $n_2=3$.

![Left: the four Sylow 3-subgroups of the symmetric group on four letters share just the identity. Right: conjugating by the cycle (1 2 3) permutes three of these subgroups and fixes the fourth, so their number is 1 modulo 3](../../../figures/abstract-algebra/groups/sylow-3-subgroups-s4.svg)

The right side of the figure is the proof of the congruence in action: $P_4$, generated by $(1\,2\,3)$, fixes itself and moves the remaining three in one orbit of size three.

## Restricting the possible groups

**Order 15.** We have $n_3\mid5$ and $n_3\equiv1\pmod3$, so $n_3=1$; also $n_5\mid3$ and $n_5\equiv1\pmod5$, so $n_5=1$. An element of order $3$ lies in the only subgroup of order three, so there are $2$ of them; similarly there are $4$ of order $5$. With the identity this accounts for $7$ elements. The other $8$ must have order $15$, so every group of order 15 is cyclic. The check agrees: the cyclic group has $\phi(15)=8$ generators, with $\phi$ Euler's function.

**Order 21.** Now $n_7\mid3$ forces $n_7=1$, but $n_3\mid7$ allows both $1$ and $7$. Both occur. The value $1$ belongs to the cyclic group, and $7$ to the group of maps $x\mapsto ax+b$ of $\mathbb Z_7$ with $a\in\{1,2,4\}$, which is not abelian. The theorems restrict; they do not always decide.

**Order 30.** Such a group is never simple, meaning that it has a normal subgroup other than itself and $\{e\}$. If neither $n_3$ nor $n_5$ were one, then $n_3=10$ and $n_5=6$. Subgroups of prime order meet pairwise in $\{e\}$, so this would give $10\cdot2=20$ elements of order three and $6\cdot4=24$ of order five. That is $44$ elements in a group of $30$, a contradiction.

## Common mistakes

- **Expecting every divisor to be the order of a subgroup.** The theorem concerns the largest power of each prime. The alternating group $A_4$, of order $12$, has no subgroup of order $6$.
- **Reading the list of allowed values as a list of facts.** For order $24$, $n_3$ may be $1$ or $4$; $S_4$ has $4$ and the cyclic group has $1$.
- **Assuming Sylow $p$-subgroups meet trivially.** This holds when they have order $p$. The three Sylow 2-subgroups of $S_4$ share four elements: the identity and the three products of two disjoint transpositions.
- **Forgetting that conjugate does not mean equal.** Conjugate subgroups are isomorphic, but a subgroup that is not normal has at least one conjugate that is a different subset.

## Where it leads

Showing that some Sylow subgroup is normal is the standard first step in deciding whether a group of given order can be [simple](solvable-and-simple-groups.md). In an abelian group every subgroup is normal, so there is one Sylow subgroup for each prime, which is the first layer of the classification of [finitely generated abelian groups](finitely-generated-abelian-groups.md). More examples of small groups are in [finite groups](../../algebra/group-theory/finite-groups.md).

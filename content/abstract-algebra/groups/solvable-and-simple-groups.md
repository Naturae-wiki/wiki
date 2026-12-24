---
id: abstract-algebra/groups/solvable-and-simple-groups
title: "Solvable and simple groups"
summary: "Breaking a group into simple pieces, composition series, and why the alternating group on five letters is simple."
prerequisites: [abstract-algebra/groups/quotient-groups-and-homomorphisms, algebra/group-theory/finite-groups]
tags: [group-theory, simple-groups, solvable-groups]
aliases: [Gruppi risolubili e gruppi semplici, Serie di composizione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter 'Find all groups' (H113/sylow.tex), section on simple groups and Jordan-Hölder: definitions, theorem, the example of order 12."
  - title: "Solvable group"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Solvable_group"
    license: "CC-BY-SA-4.0"
    note: "Definitions by abelian factors and by the derived series, closure properties, S5 not solvable."
---

A normal subgroup lets us cut a group into two smaller groups: the subgroup and the quotient. If either piece can be cut again, we cut it again. For a finite group the process stops, and what remains are pieces with no way left to cut them, the simple groups. They play a role like that of prime numbers in factorisation. Some groups break into very tame pieces, cyclic groups of prime order, and these are the solvable groups. Others contain a large non-commutative block that cannot be broken. The smallest such block is the group of even permutations of five objects, and most of this page leads to a proof that it is indeed unbreakable.

## Simple groups

A group $G$ is **simple** if $G\neq\{1\}$ and its only normal subgroups are $\{1\}$ and $G$. By the theory of [quotient groups and homomorphisms](quotient-groups-and-homomorphisms.md), this says that every homomorphism out of $G$ is either injective or trivial, because its kernel is normal.

**The abelian case.** An abelian group is simple exactly when it is cyclic of prime order.

*Proof.* In an abelian group every subgroup is normal, so "simple" means "nontrivial, with no subgroups besides the two obvious ones". If $|G|=p$ is prime, Lagrange's theorem allows only subgroups of order $1$ and $p$, so $G$ is simple. Conversely, let $G$ be abelian and simple and take $g\neq 1$. The subgroup $\langle g\rangle$ is not trivial, so it is $G$, and $G$ is cyclic. If $G$ were infinite, $\langle g^2\rangle$ would be a proper nontrivial subgroup. So $|G|=n$ is finite, and if $n=ab$ with $a,b>1$, then $\langle g^a\rangle$ has order $b$, with $1<b<n$, which is again impossible. Hence $n$ is prime. $\blacksquare$

## Composition series

A **composition series** of $G$ is a chain

$$
\{1\}=G_0\trianglelefteq G_1\trianglelefteq\cdots\trianglelefteq G_n=G
$$

in which each $G_i$ is normal in the next group $G_{i+1}$ and each **composition factor** $G_{i+1}/G_i$ is simple.

Every finite group has one. Start from the chain $\{1\}\trianglelefteq G$ (for $G \ne \{1\}$). If some factor $G_{i+1}/G_i$ is not simple, it has a normal subgroup other than the two obvious ones; its preimage in $G_{i+1}$ is a group strictly between $G_i$ and $G_{i+1}$, normal in $G_{i+1}$, and it contains $G_i$ as a normal subgroup. Insert it. Each insertion makes the chain longer, and a chain of distinct subgroups of a finite group has bounded length, so the process ends with all factors simple.

The **Jordan–Hölder theorem** says that two composition series of the same finite group have the same factors, counted with multiplicity, up to order and isomorphism. We use it here as motivation and do not prove it. For the cyclic group of order $12$, the chains through subgroups of orders $1,2,4,12$ and $1,3,6,12$ have factors of orders $2,2,3$ and $3,2,2$: the same list in a different order, matching $12=2\cdot2\cdot3$.

The factors do not determine the group. Both $\mathbb Z/6$ and the symmetric group $S_3$ have factors of orders $2$ and $3$, yet one is abelian and the other is not.

## Solvable groups

A group $G$ is **solvable** if it has a chain $\{1\}=G_0\trianglelefteq\cdots\trianglelefteq G_n=G$, each term normal in the next, whose factors $G_{i+1}/G_i$ are all abelian. Every abelian group is solvable, with the chain $\{1\}\trianglelefteq G$.

**Theorem.** Let $G$ be a group.

1. If $G$ is solvable, so is every subgroup $H$.
2. If $G$ is solvable and $N\trianglelefteq G$, then $G/N$ is solvable.
3. If $N\trianglelefteq G$ and both $N$ and $G/N$ are solvable, then $G$ is solvable.

*Proof.* (1) Put $H_i=H\cap G_i$. The homomorphism $H_{i+1}\to G_{i+1}/G_i$, $h\mapsto hG_i$, has kernel $H\cap G_i=H_i$. So $H_i$ is normal in $H_{i+1}$ and $H_{i+1}/H_i$ is isomorphic to a subgroup of an abelian group.

(2) Let $\pi\colon G\to G/N$ be the projection. Since $G_i$ is normal in $G_{i+1}$, the image $\pi(G_i)$ is normal in $\pi(G_{i+1})$. The map $G_{i+1}\to\pi(G_{i+1})/\pi(G_i)$ is surjective and sends $G_i$ to the identity, so its target is a quotient of the abelian group $G_{i+1}/G_i$, hence abelian.

(3) Take a chain $\{1\}=Q_0\trianglelefteq\cdots\trianglelefteq Q_m=G/N$ with abelian factors. The preimages $\pi^{-1}(Q_j)$ run from $N$ to $G$, each is normal in the next, and $\pi^{-1}(Q_{j+1})/\pi^{-1}(Q_j)\cong Q_{j+1}/Q_j$ is abelian. Put a chain for $N$ in front of them. $\blacksquare$

**Corollary.** A finite group is solvable if and only if all its composition factors are cyclic of prime order.

*Proof.* If the factors are cyclic they are abelian, and the composition series itself shows that $G$ is solvable. Conversely, a composition factor $S$ of a solvable group is a quotient of a subgroup, so it is solvable by (1) and (2). Take a chain for $S$ with abelian factors and distinct terms. The last term before $S$ is normal in $S$ and proper, so it is trivial. Hence $S$ is abelian, and by the first section it is cyclic of prime order. $\blacksquare$

**Example.** In $S_4$ let $V=\{1,(12)(34),(13)(24),(14)(23)\}$. Conjugation keeps the cycle type, so $V$ is normal in $S_4$. The chain

$$
\{1\}\trianglelefteq\langle(12)(34)\rangle\trianglelefteq V\trianglelefteq A_4\trianglelefteq S_4
$$

has orders $1,2,4,12,24$ and factors of orders $2,2,3,2$, all prime. So $S_4$ is solvable.

## The alternating group on five letters is simple

The group $A_5$ of even permutations of $\{1,\dots,5\}$ has $60$ elements. A normal subgroup is a union of conjugacy classes, one of them $\{1\}$, and its order divides $60$. We find the classes and count.

The elements of $A_5$ are the identity, $20$ three-cycles, $15$ products of two disjoint transpositions, and $24$ five-cycles: $1+20+15+24=60$. In $S_5$ each cycle type is one class. The size of a class is the order of the group divided by the order of the centraliser, so centralisers in $S_5$ have order $120/20=6$, $120/15=8$ and $120/24=5$ respectively. Now restrict to even permutations.

- The three-cycle $(123)$ commutes with the odd permutation $(45)$. So exactly half of its centraliser is even, that is $3$ elements, and its class in $A_5$ has $60/3=20$ elements.
- The element $(12)(34)$ commutes with the odd permutation $(12)$. Its even centraliser has $4$ elements, and its class has $60/4=15$.
- The centraliser of a five-cycle is the group of its $5$ powers, all even. Its class has $60/5=12$ elements, so the $24$ five-cycles form two classes.

The class sizes are $1,12,12,15,20$. A normal subgroup has order $1$ plus a sum of some of $12,12,15,20$, which gives

$$
1,\;13,\;16,\;21,\;25,\;28,\;33,\;36,\;40,\;45,\;48,\;60 .
$$

Of these, only $1$ and $60$ divide $60$. So $A_5$ has no other normal subgroup: it is simple. $\blacksquare$

![Orders allowed by the class sizes of $A_5$ (top) against the divisors of 60 (bottom). A normal subgroup must appear in both rows, which happens at 1 and 60.](../../../figures/abstract-algebra/groups/orders-of-normal-subgroups-of-a5.svg)

As a check of the method, apply it to $A_4$, whose classes have sizes $1,3,4,4$. Here $1+3=4$ does divide $12$, and the subgroup $V$ above really is normal. The argument does not claim simplicity where it fails.

Since $A_5$ is simple and not abelian, it is not solvable. By part (1) of the theorem, neither is $S_5$, nor any $S_n$ with $n\ge5$, because these contain a copy of $A_5$. In fact $A_n$ is simple for every $n\ge5$; the count above proves this for $n=5$ alone.

## Common mistakes

- **Normality is not transitive.** In the chain for $S_4$, the subgroup $\langle(12)(34)\rangle$ is normal in $V$ but not in $S_4$: conjugating by $(23)$ gives $(13)(24)$. A chain asks for each term to be normal in the *next*, not in the whole group.
- **A divisor-order coincidence is a necessary condition.** If a sum of class sizes divides the order, there may still be no normal subgroup; one has to check closure under products.
- **"Simple" does not mean small or easy.** It means indivisible by quotients.
- **Infinite groups can lack a composition series.** The group $\mathbb Z$ is solvable, but each nontrivial subgroup contains a smaller nontrivial one, so no first simple step exists.

## Where it leads

The name "solvable" comes from equations. In [Galois theory](../fields-and-galois-theory/galois-theory.md) a polynomial receives a finite group, and over the rational numbers its roots can be written with radicals exactly when that group is solvable. The failure of $S_5$ is the heart of the [insolvability of the quintic](../fields-and-galois-theory/insolvability-of-the-quintic.md). To find normal subgroups in other [finite groups](../../algebra/group-theory/finite-groups.md), the standard tools are the [Sylow theorems](sylow-theorems.md) and [group actions](group-actions.md).

---
id: abstract-algebra/groups/free-groups-and-presentations
title: "Free groups and presentations"
summary: "Groups with no relations but the necessary ones, and describing any group by generators and relations."
prerequisites: [abstract-algebra/groups/quotient-groups-and-homomorphisms]
tags: [group-theory, free-groups, presentations]
aliases: [Gruppi liberi e presentazioni, Generatori e relazioni]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter 'Homomorphisms and quotient groups' (H113/quotient.tex): presentations, the dihedral group, free groups, undecidability remark."
  - title: "Free group"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Free_group"
    license: "CC-BY-SA-4.0"
    note: "Reduced words, universal property, rank, every group as a quotient of a free group, Nielsen-Schreier theorem."
---

Take two symbols, $a$ and $b$, and write down strings made of them and of their inverses. The one simplification allowed is the unavoidable one: a symbol next to its own inverse cancels. Strings multiply by being written one after the other. The result is a group in which nothing happens by accident, so it is called free. Any other group with two generators is obtained from it by declaring that certain strings are equal to the identity. This can turn a group, even an infinite one, into a short text: a list of generators and a list of relations.

## Words and reduced words

Let $X$ be a set. For each $x\in X$ take a new symbol $x^{-1}$, and set $(x^{-1})^{-1}=x$. A **word** is a finite sequence $s_1s_2\cdots s_k$ of these symbols, including the empty word, written $1$. A word is **reduced** if no symbol stands next to its inverse. For instance $aba^{-1}b$ is reduced and $abb^{-1}a$ is not; cancelling $bb^{-1}$ gives $aa$.

Call two words equivalent if one can be changed into the other by finitely many insertions and deletions of pairs $ss^{-1}$. The **free group** $F(X)$ is the set of equivalence classes, with the product given by writing one word after another. The product is well defined, since changing either factor by an insertion or deletion changes the result by the same one. It is associative because joining strings is. The empty word is the identity, and the inverse of $s_1\cdots s_k$ is $s_k^{-1}\cdots s_1^{-1}$.

**Theorem (normal form).** Each class contains exactly one reduced word.

*Proof.* At least one: delete pairs $ss^{-1}$ while there are any; the length drops each time, so this stops at a reduced word.

At most one: let $W$ be the set of reduced words. For each symbol $s$ define a map $\sigma_s\colon W\to W$. If $w$ begins with $s^{-1}$, then $\sigma_s(w)$ is $w$ without that first symbol; otherwise $\sigma_s(w)=sw$. In both cases the result is reduced. We check that $\sigma_{s^{-1}}(\sigma_s(w))=w$.

- If $w=s^{-1}u$, then $\sigma_s(w)=u$. Since $w$ is reduced, $u$ does not begin with $s$, so $\sigma_{s^{-1}}(u)=s^{-1}u=w$.
- Otherwise $\sigma_s(w)=sw$ begins with $s$, and $\sigma_{s^{-1}}$ removes it, giving $w$.

The same holds with $s$ and $s^{-1}$ exchanged, so $\sigma_s$ and $\sigma_{s^{-1}}$ are inverse permutations of $W$. To a word $s_1\cdots s_k$ assign the permutation $\sigma_{s_1}\circ\cdots\circ\sigma_{s_k}$. Inserting or deleting $ss^{-1}$ does not change it, so it depends on the class alone. If the word is reduced, applying the permutation to the empty word adds $s_k$, then $s_{k-1}$, and so on, with no cancellation, and returns $s_1\cdots s_k$ itself. Two equivalent reduced words therefore coincide. $\blacksquare$

So in a free group we can decide whether two words are equal: reduce both and compare. When $X=\{a,b\}$ there are $4$ choices for the first symbol and $3$ for each later one, hence $4\cdot3^{k-1}$ reduced words of length $k\ge1$: $4,12,36,108$ for $k=1,\dots,4$.

![The free group on $a$ and $b$ drawn as a tree, up to words of length 4. Moving right or left multiplies on the right by $a$ or $a^{-1}$, moving up or down by $b$ or $b^{-1}$. There are no closed loops, because there are no relations.](../../../figures/abstract-algebra/groups/free-group-tree.svg)

## The universal property

**Theorem.** Let $G$ be a group and $f\colon X\to G$ any function. There is exactly one homomorphism $\varphi\colon F(X)\to G$ with $\varphi(x)=f(x)$ for all $x\in X$.

*Proof.* A homomorphism must send $x^{-1}$ to $f(x)^{-1}$ and a word to the product of the images of its symbols, so there is at most one. Define $\varphi$ by this rule. Inserting $ss^{-1}$ in a word inserts $\varphi(s)\varphi(s)^{-1}=1$ in the product, so $\varphi$ is well defined on classes, and joining words multiplies the images. $\blacksquare$

One consequence is that the number of generators can be recovered. If $X$ has $n$ elements, homomorphisms $F(X)\to\mathbb Z/2$ correspond to functions $X\to\mathbb Z/2$, and there are $2^n$ of them. So $F(X)$ and $F(Y)$ with $X,Y$ finite can be isomorphic only if $X$ and $Y$ have equally many elements. This number is the **rank**; we write $F_n$ for the free group of rank $n$. The group $F_1$ is $\mathbb Z$, and $F_n$ is not abelian for $n\ge2$, since $ab$ and $ba$ are different reduced words.

## Presentations

Let $R$ be a set of words in $X$. The **normal closure** $N$ of $R$ is the smallest normal subgroup of $F(X)$ containing $R$; it consists of the products of conjugates $grg^{-1}$ and $gr^{-1}g^{-1}$ with $r\in R$ and $g \in F(X)$. The group with **presentation** $\langle X\mid R\rangle$ is the [quotient](quotient-groups-and-homomorphisms.md) $F(X)/N$. A relation written $u=v$ stands for the word $uv^{-1}$.

**Every group has a presentation.** Given $G$, choose a set $X$ of generators ($X=G$ will do). The homomorphism $F(X)\to G$ extending the inclusion is surjective. Let $K$ be its kernel; by the first isomorphism theorem $G\cong F(X)/K$, so $G=\langle X\mid K\rangle$. The interesting question is whether $X$ and $R$ can be chosen small.

**Von Dyck's theorem.** Let $f\colon X\to G$ be a function such that every relation in $R$ becomes true in $G$ when each $x$ is replaced by $f(x)$. Then $f$ extends to a unique homomorphism $\langle X\mid R\rangle\to G$. If the elements $f(x)$ generate $G$, it is surjective.

*Proof.* Let $\varphi\colon F(X)\to G$ be the homomorphism of the universal property. Its kernel is a normal subgroup containing $R$, so it contains $N$, and $\varphi$ factors through $F(X)/N$. The extension is unique because the images of $X$ generate $\langle X\mid R\rangle$. Its image is the subgroup generated by the elements $f(x)$, so it is surjective when these generate $G$. $\blacksquare$

## Worked example: the dihedral group

Let $n\ge3$ and

$$
G=\langle r,s\mid r^n=1,\ s^2=1,\ srs^{-1}=r^{-1}\rangle .
$$

We show that $G$ is the group $D$ of the $2n$ symmetries of a regular $n$-gon, in two steps.

*At most $2n$ elements.* The last relation gives $sr=r^{-1}s$, and then also $sr^{-1}=rs$. So in any word we can move each $s$ to the right end past the powers of $r$. Every element equals $r^is^j$, and by the first two relations we may take $0\le i<n$ and $j\in\{0,1\}$.

*At least $2n$ elements.* Send $r$ to the rotation by $2\pi/n$ and $s$ to a reflection. The three relations hold for these symmetries, and together they generate $D$. By von Dyck's theorem there is a surjection $G\to D$, so $|G|\ge2n$.

Hence $|G|=2n$ and the surjection is an isomorphism. For $n=4$, the word $srsr^2s$ becomes $(srs)r^2s=r^{-1}r^2s=rs$, a check one can repeat with a paper square.

Drop the relation $r^n=1$ and the first step no longer bounds $i$. The group becomes infinite: it maps onto the symmetries of $\mathbb Z$ generated by $x\mapsto x+1$ and $x\mapsto-x$, where the powers of $r$ are all different.

## Common mistakes

- **Reading too much into a presentation.** The relations say what must hold, and the group may be smaller than it looks. Consider $\langle a,b\mid aba^{-1}=b^2,\ bab^{-1}=a^2\rangle$. The relations give $ab=b^2a$ and $ba=a^2b$. Then $ab=b(ba)=ba^2b$, so $a=ba^2$. But $ba^2=(ba)a=a^2ba=a^4b$, so $a=a^4b$ and $b=a^{-3}$. Now $a$ and $b$ commute, the relations become $b=b^2$ and $a=a^2$, and the group is trivial.
- **Giving an upper bound and stopping.** Rewriting words bounds the order from above. To bound it from below, produce a group in which the relations hold.
- **Confusing free with free abelian.** The group $\mathbb Z^2=\langle a,b\mid ab=ba\rangle$ is free among abelian groups, but it is not a free group: a free group is abelian only for rank $0$ or $1$.
- **Expecting an algorithm.** For some finite presentations there is no procedure deciding whether a given word equals the identity. Easy cases, such as the free group, are not typical.

## Where it leads

By the Nielsen–Schreier theorem, not proved here, every subgroup of a free group is free; a subgroup of finite index $e$ in $F_n$ has rank $1+e(n-1)$, so $F_2$ contains free groups of larger rank. In topology, free groups are the [fundamental groups](../../topology/algebraic-topology/fundamental-group.md) of circles joined at a point, and gluing discs onto them adds relations. Presentations with commuting generators lead to [finitely generated abelian groups](finitely-generated-abelian-groups.md), where the classification is complete. For the basic language, see [groups and subgroups](../../algebra/group-theory/groups-and-subgroups.md).

---
id: abstract-algebra/groups/group-actions
title: "Group actions"
summary: "Groups moving the points of a set, orbits and stabilisers, and counting orbits with Burnside's lemma."
prerequisites: [abstract-algebra/groups/quotient-groups-and-homomorphisms]
tags: [group-theory, group-action, counting]
aliases: [azione di un gruppo, orbite e stabilizzatori, lemma di Burnside]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "File tex/H113/action.tex: definition of action, orbits, stabilisers, orbit-stabiliser theorem, Burnside's lemma, conjugation, class equation."
---

Groups are usually met while doing something: rotating a cube, shuffling cards, relabelling the corners of a square. A group action makes this precise. It separates the group, which only knows how moves combine, from the set of things being moved. Two questions then organise everything: where can a given point go, and which moves leave it where it is? The answers are tied together by a simple count, and that count solves problems that look unrelated to groups, such as how many different necklaces can be made.

## Definition

An **action** of a group $G$ on a set $X$ is a map $G\times X\to X$, written $(g,x)\mapsto g\cdot x$, such that for all $g,h\in G$ and $x\in X$
$$
e\cdot x=x,\qquad (gh)\cdot x=g\cdot(h\cdot x).
$$
The second rule says that acting with a product means acting with $h$ first and then with $g$.

For a fixed $g$, let $\rho_g(x)=g\cdot x$. The rules give $\rho_{g^{-1}}\rho_g=\rho_e=\mathrm{id}$ and likewise $\rho_g\rho_{g^{-1}}=\mathrm{id}$, so $\rho_g$ is a bijection of $X$. They also give $\rho_{gh}=\rho_g\rho_h$. Hence $g\mapsto\rho_g$ is a [homomorphism](quotient-groups-and-homomorphisms.md) from $G$ to the group $\mathrm{Sym}(X)$ of permutations of $X$. Conversely, any homomorphism $\rho:G\to\mathrm{Sym}(X)$ defines an action by $g\cdot x=\rho(g)(x)$. The two descriptions are equivalent. The action is **faithful** if the kernel is trivial, that is, if different elements of $G$ move $X$ differently.

Some standard examples:

- $S_n$ acts on $\{1,\dots,n\}$.
- Invertible $n\times n$ matrices act on column vectors.
- $G$ acts on itself by left multiplication, $g\cdot x=gx$. If $gx=x$ then $g=e$, so this action is faithful. It embeds $G$ in $\mathrm{Sym}(G)$, which is Cayley's theorem.
- $G$ acts on itself by conjugation, $g\cdot x=gxg^{-1}$.

## Orbits and stabilisers

The **orbit** of $x$ is $Gx=\{g\cdot x:g\in G\}$, a subset of $X$. The **stabiliser** of $x$ is $G_x=\{g\in G:g\cdot x=x\}$, a subset of $G$.

The stabiliser is a subgroup: it contains $e$; if $g,h$ fix $x$ then $(gh)\cdot x=g\cdot x=x$; and if $g\cdot x=x$, applying $g^{-1}$ gives $x=g^{-1}\cdot x$.

The orbits partition $X$. Write $x\sim y$ if $y=g\cdot x$ for some $g$. This is reflexive (take $e$), symmetric (use $g^{-1}$) and transitive (use products), so it is an equivalence relation, and its classes are the orbits. An action with a single orbit is called **transitive**.

**Orbit-stabiliser theorem.** For every $x\in X$ the map $gG_x\mapsto g\cdot x$ is a bijection from the left cosets of $G_x$ to the orbit $Gx$. If $G$ is finite, then
$$
|G|=|Gx|\,|G_x| .
$$

*Proof.* For $g,h\in G$,
$$
g\cdot x=h\cdot x\iff h^{-1}g\cdot x=x\iff h^{-1}g\in G_x\iff gG_x=hG_x .
$$
From right to left this shows that the map is well defined, and from left to right that it is injective. It is surjective by definition of the orbit. For finite $G$, Lagrange's theorem says that there are $|G|/|G_x|$ cosets. $\square$

**Check on the cube.** Count the rotations of a cube. They act transitively on the 6 faces, and a face is preserved by 4 rotations, so there are $6\cdot4=24$. Using vertices, $8\cdot3=24$; using edges, $12\cdot2=24$. Three different orbits give the same group order.

## Burnside's lemma

Write $X^g=\{x\in X:g\cdot x=x\}$ for the points fixed by $g$. When $G$ and $X$ are finite, the number of orbits is the average number of fixed points:
$$
\text{number of orbits}=\frac1{|G|}\sum_{g\in G}|X^g| .
$$

*Proof.* Count the pairs $(g,x)$ with $g\cdot x=x$ in two ways. Grouping by $g$ gives $\sum_g|X^g|$. Grouping by $x$ gives $\sum_x|G_x|$, which by the orbit-stabiliser theorem equals
$$
\sum_{x\in X}\frac{|G|}{|Gx|}=|G|\sum_{\text{orbits }O}\ \sum_{x\in O}\frac1{|O|}=|G|\sum_{\text{orbits }O}1 ,
$$
because the $|O|$ terms of an orbit add up to one. Divide by $|G|$. $\square$

## Worked example: colouring a square

Colour each corner of a square black or white, and regard two colourings as equal if a rotation turns one into the other. Here $G=\{e,r,r^2,r^3\}$ acts on a set $X$ of $2^4=16$ colourings. A colouring is fixed by a rotation if it is constant along each cycle of corners:

- $e$ has four cycles and fixes $2^4=16$ colourings;
- $r$ and $r^3$ move all corners in one cycle and fix $2$ each;
- $r^2$ has two cycles of opposite corners and fixes $2^2=4$.

The number of orbits is $(16+2+4+2)/4=6$.

![The sixteen black and white colourings of the corners of a square, one row for each of the six orbits under rotation. Row sizes are 1, 4, 4, 2, 4 and 1](../../../figures/abstract-algebra/groups/square-colouring-orbits.svg)

The figure confirms this by listing all of them. The orbit sizes $1,4,4,2,4,1$ add up to 16 and each divides 4, as they must. The row of size two contains the colourings with opposite corners equal, whose stabiliser is $\{e,r^2\}$. Simply dividing, $16/4=4$, gives the wrong answer, because not every orbit has four elements.

With $k$ colours the same reasoning gives $(k^4+k^2+2k)/4$, which is $6$ for $k=2$ and $24$ for $k=3$. If reflections are allowed too, the group has 8 elements. The two mirrors through opposite corners have three cycles each, and the two through midpoints of sides have two, so the count becomes $(k^4+k^2+2k+2k^3+2k^2)/8$. For $k=2$ this is $48/8=6$ again, but for $k=3$ it is $168/8=21$: three pairs of three-colour patterns are mirror images that no rotation can match.

## Conjugation and the class equation

For the conjugation action, orbits are conjugacy classes and the stabiliser of $x$ is its **centraliser** $C(x)=\{g:gx=xg\}$. An element forms a class on its own exactly when it lies in the **centre** $Z(G)$, the set of elements commuting with all of $G$. For finite $G$, adding up the orbits gives the **class equation**
$$
|G|=|Z(G)|+\sum_i\frac{|G|}{|C(x_i)|},
$$
with one representative $x_i$ from each class of size greater than one. For $S_3$ it reads $6=1+2+3$.

**Consequence.** If $|G|=p^n$ with $p$ prime and $n\ge1$, then $Z(G)\ne\{e\}$. Each term in the sum is a divisor of $p^n$ greater than one, so it is a multiple of $p$. Therefore $p$ divides $|Z(G)|$, which is at least one and so at least $p$.

The hypothesis matters: $S_3$ has order $6$, not a prime power, and its centre is trivial.

The same argument works for any action of such a group on a finite set $X$: every orbit has size one or a multiple of $p$, so the number of points fixed by the whole group is congruent to $|X|$ modulo $p$.

## Common mistakes

- **Confusing the two sides.** An orbit lives in $X$, a stabiliser lives in $G$.
- **Assuming all points in an orbit have the same stabiliser.** They have conjugate ones: $G_{g\cdot x}=gG_xg^{-1}$. Each vertex of an equilateral triangle is fixed by its own mirror.
- **Using right multiplication carelessly.** Setting $g\cdot x=xg$ gives $(gh)\cdot x=xgh$ but $g\cdot(h\cdot x)=xhg$. It is a left action only if $G$ is abelian; $g\cdot x=xg^{-1}$ repairs it.
- **Fixed points of what?** $X^g$ in Burnside's lemma refers to one element $g$, while the congruence modulo $p$ concerns points fixed by every element.

## Where it leads

Letting a group act on its own subsets, cosets and subgroups proves the [Sylow theorems](sylow-theorems.md). Actions by linear maps are [group representations](../../algebra/group-theory/group-representations.md). In [Galois theory](../fields-and-galois-theory/galois-theory.md) a group permutes the roots of a polynomial, and conjugacy classes are the starting point for [finite groups](../../algebra/group-theory/finite-groups.md) and their characters.

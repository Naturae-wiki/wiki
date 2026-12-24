---
id: topology/algebraic-topology/covering-spaces
title: "Covering spaces"
summary: "Spaces that unwrap another, lifting of paths, and the match between coverings and subgroups."
prerequisites: [topology/algebraic-topology/fundamental-group]
tags: [algebraic-topology, coverings]
aliases: ["Rivestimenti", "Spazi di rivestimento"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter Covering projections: even coverings, lifting, fibre correspondence, injectivity, coverings of the circle, classification."
---

A helix above a circle looks, over any short arc, like a stack of separate copies of that arc. Only when one walks all the way round does one notice that the floors are joined: the walk ends one floor higher than it began. A covering space is a space above another that is locally such a stack of copies. The way its floors are joined records loops downstairs, and this turns questions about the [fundamental group](fundamental-group.md) into questions about spaces, and back.

## Definition

Let $p:E\to B$ be continuous. An open set $U\subseteq B$ is **evenly covered** if $p^{-1}(U)$ is a disjoint union of open sets $S_i\subseteq E$, the **sheets** over $U$, such that each restriction $p|_{S_i}:S_i\to U$ is a [homeomorphism](../general-topology/continuous-maps-and-homeomorphisms.md). The map $p$ is a **covering** if it is surjective and every point of $B$ has an evenly covered open neighbourhood. The set $p^{-1}(b)$ is the **fibre** over $b$.

Over an evenly covered set every fibre has one point in each sheet, so the number of points in the fibre is locally constant. If $B$ is [connected](../general-topology/connectedness.md) it is constant, and is called the number of sheets.

- $\mathbb R\to S^1$, $x\mapsto e^{2\pi\mathrm ix}$, has infinitely many sheets, one for each integer.
- $S^1\to S^1$, $z\mapsto z^n$ with $n\ge1$, has $n$ sheets.
- $S^2\to\mathbb{RP}^2$, which identifies opposite points, has two sheets.

The restriction of the first map to the open interval $(0,2)$ is still surjective and still a local homeomorphism, but it is not a covering: the point $1$ of the circle has one preimage, while its neighbours have two. Being a local homeomorphism is therefore not enough.

## Lifting

A **lift** of a continuous map $f:Y\to B$ is a continuous $\tilde f:Y\to E$ with $p\circ\tilde f=f$.

**Uniqueness.** If $Y$ is connected and two lifts $f_1,f_2$ of $f$ agree at one point, they agree everywhere.

*Proof.* Let $y\in Y$, let $U$ be an evenly covered neighbourhood of $f(y)$, and let $S_1,S_2$ be the sheets containing $f_1(y),f_2(y)$. On the open set $W=f_1^{-1}(S_1)\cap f_2^{-1}(S_2)$ the lifts take values in $S_1$ and $S_2$. If $f_1(y)=f_2(y)$ then $S_1=S_2$, and since $p$ is injective on this sheet, $f_1=f_2$ on $W$. If $f_1(y)\ne f_2(y)$ then $S_1\ne S_2$, because $p$ is injective on a single sheet, and $f_1\neq f_2$ on all of $W$. So the set where the lifts agree is open, and so is its complement. As $Y$ is connected and the first set is not empty, it is $Y$. $\blacksquare$

**Existence.** Let $Q=[0,1]$ or $Q=[0,1]^2$, let $F:Q\to B$ be continuous and let $p(e_0)=F(0)$. There is exactly one lift $\tilde F$ with $\tilde F(0)=e_0$.

*Proof.* We treat the square; the interval is the same with one coordinate. The preimages of evenly covered open sets form an open cover of $Q$. Since $Q$ is a [compact](../general-topology/compactness.md) metric space, this cover has a Lebesgue number, so for large $N$ each of the $N^2$ closed squares of side $\frac1N$ is mapped into an evenly covered set. Order the squares row by row, from left to right, starting at the corner $0$. Suppose the lift is built on the union $K$ of the squares before $Q'$. The intersection $Q'\cap K$ is the left side of $Q'$, its bottom side, or both, so it is connected and not empty (for the first square, use the corner $0$ instead). Let $F(Q')\subseteq U$ with $U$ evenly covered. The lift already built sends $Q'\cap K$ to a connected subset of $p^{-1}(U)$, hence into a single sheet $S$. Define $\tilde F=(p|_S)^{-1}\circ F$ on $Q'$. On $Q'\cap K$ this agrees with the old lift, since both values lie in $S$ over the same point. Two continuous maps on closed sets that agree on the intersection glue to a continuous map. After $N^2$ steps the lift is complete, and uniqueness was proved above. $\blacksquare$

**Consequence.** If $\alpha\simeq\beta$ are paths in $B$, homotopic with fixed ends, their lifts from the same $e_0$ have the same end and are homotopic with fixed ends. Indeed, lift the homotopy. On the two sides of the square where the homotopy is constant, the lift is constant by uniqueness, and the other two sides are the lifts of $\alpha$ and $\beta$.

## Subgroups and fibres

**Theorem.** Let $p:E\to B$ be a covering with $E$ path-connected, $p(e_0)=b_0$, and $G=\pi_1(B,b_0)$. Then

1. $p_*:\pi_1(E,e_0)\to G$ is injective; its image $H$ consists of the classes of loops whose lift from $e_0$ is closed;
2. sending $[\gamma]$ to the end $\tilde\gamma(1)$ of its lift from $e_0$ gives a bijection between the cosets $Hg$ and the fibre $p^{-1}(b_0)$.

So the number of sheets is the index of $H$ in $G$.

*Proof.* (1) If $p\circ\delta$ is homotopic to a constant, its lift $\delta$ is homotopic to the lift of the constant, which is constant. So the kernel is trivial. If $\tilde\gamma$ is closed, $[\gamma]=p_*[\tilde\gamma]\in H$. Conversely, if $\gamma\simeq p\circ\delta$ with $\delta$ a loop at $e_0$, then $\tilde\gamma$ ends where $\delta$ does, at $e_0$.

(2) The end depends on the class alone, by the consequence above. If the lifts of $\alpha$ and $\beta$ have the same end, then $\tilde\alpha$ followed by $\tilde\beta$ reversed is a closed lift of $\alpha*\bar\beta$. Conversely, if the lift of $\alpha*\bar\beta$ from $e_0$ is closed, its second half, reversed, is a lift of $\beta$ from $e_0$, so it is $\tilde\beta$, and it ends at $\tilde\alpha(1)$. By (1) the lifts therefore have the same end exactly when $[\alpha][\beta]^{-1}\in H$, that is $H[\alpha]=H[\beta]$. Finally, any $e\in p^{-1}(b_0)$ is reached: take a path in $E$ from $e_0$ to $e$ and project it to a loop in $B$. $\blacksquare$

**Classification (not proved here).** Let $B$ be path-connected and locally path-connected, and suppose each point has a neighbourhood whose loops all contract in $B$. Then every subgroup $H\le\pi_1(B,b_0)$ arises from a covering with path-connected $E$ and a base point $e_0$, unique up to an isomorphism respecting $p$ and base points. If base points are ignored, conjugate subgroups give isomorphic coverings. The trivial subgroup gives the **universal cover**, which is simply connected. What is missing from our argument is the construction of $E$ from $H$ and the lifting of maps from general spaces.

For the circle, $G=\mathbb Z$: the subgroup $0$ gives $\mathbb R$, and $n\mathbb Z$ gives $z\mapsto z^n$, with $n$ sheets and index $n$, as the theorem requires.

## Worked example: three floors over the figure eight

Let $B$ be two circles $a$ and $b$ joined at a point. Its group is [free](../../abstract-algebra/groups/free-groups-and-presentations.md) on $a,b$. Take three points $1,2,3$ over the junction. Let the lifts of $a$ exchange $1$ and $2$ and close up at $3$; let the lifts of $b$ exchange $2$ and $3$ and close up at $1$. Near each of the three points one $a$ arrives, one $a$ leaves, one $b$ arrives and one $b$ leaves, just as at the junction, so this is a covering.

![A covering of the figure eight with three sheets. Red edges lie over $a$, blue edges over $b$; the arrows show the direction of travel.](../../../figures/topology/algebraic-topology/three-sheets-over-the-eight.svg)

With $e_0=1$, the loop $b$ lifts to a closed path, so $b\in H$. The word $aba^{-1}$ travels $1\to2\to3\to3$, so it is not in $H$. Hence $H$ has index $3$ and is not normal. Starting instead at $3$, the lift of $b$ is open: whether a loop lifts to a loop depends on the starting floor.

We can also count. The graph $E$ has $3$ vertices and $6$ edges. A finite connected graph with $v$ vertices and $e$ edges has free fundamental group of rank $e-v+1$ (collapse a maximal tree), here $4$. The edges outside the tree $1\xrightarrow{a}2\xrightarrow{b}3$ give the generators
$$
b,\qquad a^2,\qquad ab^2a^{-1},\qquad abab^{-1}a^{-1}.
$$
Each of them, followed on the picture from $1$, does return to $1$. A free group of rank $2$ thus contains a free subgroup of rank $4$, larger in rank though of finite index.

## Common mistakes and where it leads

- *Lifting loops to loops.* A loop lifts to a path; it closes up when its class lies in $H$.
- *Forgetting the starting point.* A lift is unique once its start is chosen, and each point of the fibre gives one.
- *Confusing sheets with components.* The sheets are separate over a small set $U$, but $E$ itself may be connected.

The group of the figure eight, used above, comes from the *Seifert-van Kampen theorem*. Since spheres of dimension at least two are simply connected, coverings also link [higher homotopy groups](higher-homotopy-groups.md) of a space with those of its universal cover. The permutation of the fibre by loops is a [group action](../../abstract-algebra/groups/group-actions.md), and the correspondence with subgroups has the same shape as the one in *Galois theory*.

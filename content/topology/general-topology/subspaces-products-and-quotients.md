---
id: topology/general-topology/subspaces-products-and-quotients
title: "Subspaces, products and quotients"
summary: "Building new spaces from old: restricting, multiplying and gluing, up to the torus and the projective plane."
prerequisites: [topology/general-topology/continuous-maps-and-homeomorphisms, discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders]
tags: [topology, quotient, torus]
aliases: [topologia di sottospazio, topologia prodotto, topologia quoziente]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter Some topological constructions (quotient and product topology, torus, projective plane); subspaces in the chapter Topological spaces."
---
Tape two opposite edges of a sheet of paper together and you get a tube. Join the two ends of the tube and you get a torus, the surface of a ring. Many spaces are built in this way from simple pieces, by three operations: cutting a part out of a space, combining two spaces as coordinates, and gluing points together. Each operation needs a rule that says which sets are open in the result. In all three cases the rule makes the natural maps continuous in the most economical way: with as few open sets as possible for subspaces and products, where the maps start from the new space, and with as many as possible for quotients, where they arrive in it.

## Subspaces

Let $X$ be a topological space and $A\subseteq X$. The **subspace topology** on $A$ has as open sets the sets $U\cap A$ with $U$ open in $X$. Unions and finite intersections commute with intersecting by $A$, so the axioms hold.

A set may be open in $A$ without being open in $X$. For $A=[0,1]\subseteq\mathbb R$, the set $[0,\frac12)=(-1,\frac12)\cap A$ is open in $A$ but not in $\mathbb R$.

The inclusion $\iota:A\to X$ is [continuous](continuous-maps-and-homeomorphisms.md), since $\iota^{-1}(U)=U\cap A$. Moreover, a map $f:Z\to A$ is continuous exactly when $\iota\circ f:Z\to X$ is, because $f^{-1}(U\cap A)=(\iota\circ f)^{-1}(U)$. We may therefore test maps into the circle $S^1\subseteq\mathbb R^2$ with the two coordinates of the plane.

## Products

On $X\times Y$ the **product topology** has as basis the sets $U\times V$ with $U$ open in $X$ and $V$ open in $Y$. These sets satisfy the conditions for a basis, since $(U\times V)\cap(U'\times V')=(U\cap U')\times(V\cap V')$. A general open set is a union of such rectangles: the open disc in $\mathbb R^2$ is open, though it is not itself a rectangle.

**Proposition.** A map $f=(f_1,f_2):Z\to X\times Y$ is continuous if and only if $f_1$ and $f_2$ are continuous.

*Proof.* The projection $\pi_1:X\times Y\to X$ is continuous, as $\pi_1^{-1}(U)=U\times Y$, and similarly for $\pi_2$. If $f$ is continuous, so are $f_1=\pi_1\circ f$ and $f_2=\pi_2\circ f$. Conversely, $f^{-1}(U\times V)=f_1^{-1}(U)\cap f_2^{-1}(V)$ is open when $f_1$ and $f_2$ are continuous, and it is enough to test a basis. $\square$

For an infinite family $(X_i)_{i\in I}$ the basis consists of the products $\prod_iU_i$ with each $U_i$ open and $U_i=X_i$ for all but finitely many $i$. The restriction matters. Suppose we allowed all products of open sets (the *box topology*) on $\mathbb R^{\mathbb N}$, and take the diagonal map $\Delta(t)=(t,t,t,\dots)$. Each coordinate is continuous, yet

$$
\Delta^{-1}\left(\prod_{n\ge1}\left(-\tfrac1n,\tfrac1n\right)\right)=\bigcap_{n\ge1}\left(-\tfrac1n,\tfrac1n\right)=\{0\}
$$

is not open, so $\Delta$ would not be continuous and the proposition would fail.

## Quotients

Let $\sim$ be an [equivalence relation](../../discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders.md) on $X$ and $q:X\to X/{\sim}$, $q(x)=[x]$, the map to the set of classes. In the **quotient topology** a set $W\subseteq X/{\sim}$ is open if and only if $q^{-1}(W)$ is open in $X$. Preimages commute with unions and intersections, so this is a topology, and it is the finest one that makes $q$ continuous.

**Proposition.** Let $f:X\to Y$ be continuous and constant on each class. Then the map $\bar f:X/{\sim}\to Y$, $\bar f([x])=f(x)$, is well defined and continuous.

*Proof.* It is well defined because $f$ is constant on classes. For $V$ open in $Y$ we have $q^{-1}(\bar f^{-1}(V))=(\bar f\circ q)^{-1}(V)=f^{-1}(V)$, which is open. By definition of the quotient topology $\bar f^{-1}(V)$ is open. $\square$

To recognise a quotient, one more tool helps. It is proved on the page on [compactness](compactness.md): *a continuous bijection from a compact space to a Hausdorff space is a homeomorphism*. Closed bounded subsets of $\mathbb R^n$ are compact, and so are their quotients, being continuous images. This gives a recipe: find a continuous surjection $f:X\to Y$, with $X$ compact and $Y$ Hausdorff, that takes equal values exactly on equivalent points. Then $\bar f$ is a homeomorphism $X/{\sim}\cong Y$.

**The circle.** Take $X=[0,1]$ and identify $0$ with $1$. The map $f(s)=(\cos2\pi s,\sin2\pi s)$ is onto $S^1$, and $f(s)=f(s')$ with $s\neq s'$ happens only for $\{s,s'\}=\{0,1\}$. By the recipe $[0,1]/(0\sim1)\cong S^1$.

## The torus and the projective plane

**The torus.** On the square $[0,1]^2$ identify $(0,t)\sim(1,t)$ and $(s,0)\sim(s,1)$; the four corners then form a single class. Consider

$$
f(s,t)=(\cos2\pi s,\sin2\pi s,\cos2\pi t,\sin2\pi t)\in S^1\times S^1 .
$$

It is continuous and onto, and by the example of the circle in each coordinate it takes equal values exactly on identified points. So the glued square is $S^1\times S^1$: a quotient and a product at once. To see it in space, send the pair of angles $\alpha=2\pi s$, $\beta=2\pi t$ to

$$
\big((2+\cos\beta)\cos\alpha,\ (2+\cos\beta)\sin\alpha,\ \sin\beta\big).
$$

This map is injective: the distance from the vertical axis is $2+\cos\beta\ge1$, which with the height $\sin\beta$ fixes $\beta$, and then the direction fixes $\alpha$. As a numerical check, $(s,t)=(0,\frac14)$ and $(1,\frac14)$ both go to $(2,0,1)$.

![A square with edges glued in pairs, in the directions shown by the arrows. One pair with parallel arrows gives a cylinder, two pairs with parallel arrows a torus, two pairs with opposite arrows the projective plane. Dots of the same colour become one point.](../../../figures/topology/general-topology/glued-squares.svg)

**The projective plane.** Let $\mathbb{RP}^2=S^2/(x\sim-x)$. A line through the origin of $\mathbb R^3$ meets the sphere in two opposite points, so the points of $\mathbb{RP}^2$ correspond to these lines. Is this quotient Hausdorff? Send a unit column vector $x$ to the $3\times3$ matrix $xx^{\mathsf T}$. The map is continuous, and $x$ and $-x$ have the same image. If $xx^{\mathsf T}=yy^{\mathsf T}$, applying both sides to $y$ gives $(x\cdot y)\,x=y$, so $y$ is a unit multiple of $x$, that is $y=\pm x$. Hence $\mathbb{RP}^2$ maps continuously and injectively into $\mathbb R^9$. Two distinct points have distinct images, and the preimages of disjoint neighbourhoods separate them: $\mathbb{RP}^2$ is Hausdorff. By the recipe it is even homeomorphic to its image. For example $x=\frac13(1,2,2)$ and $-x$ both give the matrix with first row $\frac19(1,2,2)$.

Every line meets the closed upper hemisphere, once if it is not horizontal and in two opposite points of the equator if it is. Flattening the hemisphere, $\mathbb{RP}^2$ is a closed disc with opposite boundary points identified, which is the right-hand square of the figure.

## Common mistakes

- **Expecting quotients to stay Hausdorff.** Collapse $(0,1)\subseteq\mathbb R$ to a single point $p$. An open set containing the class of $0$ has as preimage an open set of $\mathbb R$ around $0$, which meets $(0,1)$, so it contains $p$. The points $[0]$ and $p$ cannot be separated.
- **Thinking that $q$ sends open sets to open sets.** For the circle, $[0,\frac14)$ is open in $[0,1]$ but its image is not open: its preimage is $[0,\frac14)\cup\{1\}$.
- **Reading the arrows carelessly.** Reversing just one of the four arrows of the torus produces a different surface, the *Klein bottle*.

## Where it leads

Products are the setting of Tychonoff's theorem, on the page about [compactness](compactness.md). Gluing polygons is the starting point of the [classification of surfaces](../algebraic-topology/classification-of-surfaces.md), and gluing triangles leads to [simplicial complexes](../algebraic-topology/simplicial-complexes-and-euler-characteristic.md).

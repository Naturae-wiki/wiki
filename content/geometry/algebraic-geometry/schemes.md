---
id: geometry/algebraic-geometry/schemes
title: "Schemes"
summary: "The spectrum of a ring with its sheaf of functions, spaces that remember multiplicity and work over the integers."
prerequisites: [geometry/algebraic-geometry/hilberts-nullstellensatz, abstract-algebra/rings/localisation-of-rings, abstract-algebra/modules-and-categories/categories-and-functors]
tags: [algebraic-geometry, schemes, commutative-algebra]
aliases: [Schemi, Spettro di un anello, Schema affine]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/alg-geom: spec-zariski, spec-sheaf, spec-examples and mor-scheme (points, topology, sections on D(f), stalks, double point, definition of scheme)."
---

A parabola and its tangent line at the vertex meet in one point, but algebra insists that they meet twice: the equation is $x^2=0$, not $x=0$. As a set of points the intersection has forgotten this. The ring of functions $k[x]/(x^2)$ has not. A scheme is a space built directly from rings, so that such information is kept. Since any commutative ring is allowed, the integers become a geometric object too, with the prime numbers as points.

All rings are commutative with $1$.

## The points and their topology

Let $A$ be a ring. Its **spectrum** $\mathrm{Spec}\,A$ is the set of prime ideals of $A$. An element $f\in A$ is treated as a function: its value at the point $\mathfrak p$ is the class of $f$ in $A/\mathfrak p$, seen in the field of fractions $\kappa(\mathfrak p)$ of that domain. The value is zero exactly when $f\in\mathfrak p$. For instance, the "function" $20$ on $\mathrm{Spec}\,\mathbb Z$ has value $6$ in $\mathbb F_7$ at the point $(7)$, and it vanishes at $(2)$ and $(5)$.

The closed sets of the **Zariski topology** are
$$
V(I)=\{\mathfrak p:\ I\subseteq\mathfrak p\},\qquad I\text{ an ideal of }A .
$$
The sets $D(f)=\{\mathfrak p: f\notin\mathfrak p\}$ are open, and they form a basis, since the complement of $V(I)$ is the union of the $D(f)$ with $f\in I$. Moreover $D(f)\cap D(g)=D(fg)$, because $\mathfrak p$ is prime.

If $k$ is algebraically closed, the [Nullstellensatz](hilberts-nullstellensatz.md) identifies the maximal ideals of $k[x_1,\dots,x_n]$ with the points of $k^n$. The spectrum has these and more. A prime that is not maximal, such as $(y-x^2)$ in $k[x,y]$, is a point whose closure $V(\mathfrak p)$ contains other points: here, all the points of the parabola. It is called the **generic point** of the parabola. The closed points are the maximal ideals.

**Proposition.** An element $f\in A$ vanishes at every point of $\mathrm{Spec}\,A$ if and only if $f$ is nilpotent.

*Proof.* If $f^n=0$, then $f^n\in\mathfrak p$ and so $f\in\mathfrak p$ for each prime $\mathfrak p$. If $f$ is not nilpotent, no power of $f$ is $0$, so the [localisation](../../abstract-algebra/rings/localisation-of-rings.md) $A[1/f]$ is not the zero ring. It therefore has a maximal ideal, and the preimage of that ideal in $A$ is a prime not containing $f$. $\blacksquare$

So functions on a spectrum are not determined by their values. The sheaf is what records the rest.

## The sheaf of functions

On the open set $D(f)$ the function $f$ has no zeros, so we allow division by it. The **structure sheaf** $\mathcal O$ of $X=\mathrm{Spec}\,A$ is determined by
$$
\mathcal O(D(f))=A[1/f],\qquad\text{in particular}\qquad \mathcal O(X)=A .
$$
The rule makes sense because the localisation depends on $D(f)$ alone: if $D(g)\subseteq D(f)$, then $f$ lies in no prime of $A[1/g]$, hence is a unit there, and there is a restriction map $A[1/f]\to A[1/g]$. For the rule to define a sheaf, compatible local functions must glue. This is the key step.

**Theorem.** Let $X=\mathrm{Spec}\,A$ be the union of the sets $D(f_i)$. Suppose $s_i\in A[1/f_i]$ are such that $s_i$ and $s_j$ have the same image in $A[1/(f_if_j)]$ for all $i,j$. Then there is exactly one $s\in A$ whose image in $A[1/f_i]$ is $s_i$ for every $i$.

*Proof.* No prime contains all the $f_i$, so they generate the unit ideal: a proper ideal would lie in a maximal one. Then $1$ is a combination of finitely many of them, and those already cover $X$. The powers $f_i^N$ of these finitely many also generate the unit ideal, because $D(f_i^N)=D(f_i)$.

*Uniqueness.* If $s$ has image $0$ in each $A[1/f_i]$, there is an $N$ with $f_i^Ns=0$ for the finitely many chosen $i$. Writing $1=\sum c_if_i^N$ gives $s=\sum c_if_i^Ns=0$.

*Existence, finite case.* Write $s_i=a_i/g_i$ with $g_i=f_i^N$, using one $N$ for all $i$. Agreement on overlaps gives an $M$ with $(g_ig_j)^M(a_ig_j-a_jg_i)=0$ for all $i,j$. Put $b_i=a_ig_i^M$ and $h_i=g_i^{M+1}$. Then $s_i=b_i/h_i$, and the relation becomes $b_ih_j=b_jh_i$. Choose $c_j$ with $1=\sum_jc_jh_j$, and let $s=\sum_jc_jb_j$. Then
$$
h_is=\sum_jc_jb_jh_i=\sum_jc_jh_jb_i=b_i ,
$$
so $s$ has image $b_i/h_i=s_i$.

*Existence, general case.* Construct $s$ from a finite subcover. For any other index $l$, the elements $s$ and $s_l$ of $A[1/f_l]$ agree in every $A[1/(f_lf_i)]$ with $i$ in the subcover. These sets cover $D(f_l)$, so uniqueness for the ring $A[1/f_l]$ gives $s=s_l$ there. $\blacksquare$

Applied to $A[1/f]$ in place of $A$, the theorem covers every $D(f)$. That a sheaf on a basis extends in one way to all open sets is a general fact, which we do not prove here. A **germ** at $\mathfrak p$ is a function defined on some open set containing $\mathfrak p$, where two functions count as equal if they agree on a smaller open set containing $\mathfrak p$.

**Proposition.** The ring of germs at $\mathfrak p$ is the localisation $A_{\mathfrak p}$, which is a local ring.

*Proof.* The sets $D(f)$ with $f\notin\mathfrak p$ are arbitrarily small neighbourhoods of $\mathfrak p$, so every germ comes from some $a/f^n\in A[1/f]$ with $f\notin\mathfrak p$. Send it to the fraction $a/f^n$ in $A_{\mathfrak p}$. This is compatible with restrictions, so it defines a ring homomorphism on germs. It is surjective, since $a/s$ with $s\notin\mathfrak p$ comes from $D(s)$. It is injective: if $a/f^n=0$ in $A_{\mathfrak p}$, then $ga=0$ for some $g\notin\mathfrak p$, so $a/f^n$ is already $0$ in $A[1/(fg)]$, that is, on the neighbourhood $D(fg)$ of $\mathfrak p$. That $A_{\mathfrak p}$ is local is proved in the page on [localisation](../../abstract-algebra/rings/localisation-of-rings.md). $\blacksquare$

## Schemes

A **locally ringed space** is a topological space with a sheaf of rings whose rings of germs are local. A morphism consists of a continuous map and a compatible pull-back of functions, under which a function that is defined near a point $q$ and vanishes at $q$ pulls back to one that vanishes at each point mapped to $q$. An **affine scheme** is a locally ringed space isomorphic to some $\mathrm{Spec}\,A$, and a **scheme** is a locally ringed space in which every point has an open neighbourhood that is an affine scheme.

Morphisms $\mathrm{Spec}\,A\to\mathrm{Spec}\,B$ correspond exactly to ring homomorphisms $B\to A$; the point $\mathfrak p$ goes to the preimage of $\mathfrak p$. We use this without proof. In the language of [categories](../../abstract-algebra/modules-and-categories/categories-and-functors.md), the category of affine schemes is equivalent to the opposite of the category of commutative rings.

Not every scheme is affine. Let $k$ be a field and let $U$ be the plane $\mathrm{Spec}\,k[x,y]$ without the origin $(x,y)$, so $U=D(x)\cup D(y)$. It is a scheme, because $D(f)$ with the restricted sheaf is the affine scheme $\mathrm{Spec}\,A[1/f]$. A function on $U$ is an element of $k[x,y,x^{-1}]$ equal to an element of $k[x,y,y^{-1}]$. The first has no $y$ in the denominator and the second has no $x$, so the function is a polynomial. Thus $\mathcal O(U)=k[x,y]$, and the inclusion of $U$ in the plane induces an isomorphism on global functions. If $U$ were affine, the inclusion would be an isomorphism, but it misses the origin.

## Worked example: multiplicity

Intersect the parabola $y=x^2$ with the line $y=c$. The intersection is the spectrum of
$$
k[x,y]/(y-x^2,\ y-c)\cong k[x]/(x^2-c).
$$
Take $k=\mathbb C$. For $c=4$ the polynomial is $(x-2)(x+2)$, and the ring is $\mathbb C\times\mathbb C$ through $f\mapsto(f(2),f(-2))$: two points. For $c=0$ the ring is $\mathbb C[x]/(x^2)$, with the single prime $(x)$. In both cases the ring has dimension $2$ over $\mathbb C$, and this dimension counts intersections with multiplicity, as [Bézout's theorem](bezouts-theorem.md) requires.

On the "double point" a polynomial $f$ restricts to $f(0)+f'(0)x$. The function $x$ has value $0$ at the only point, but it is not zero. So the double point sees a function together with its first derivative.

## Worked example: over the integers

The inclusion $\mathbb Z\to\mathbb Z[i]=\mathbb Z[x]/(x^2+1)$ gives a map $\mathrm{Spec}\,\mathbb Z[i]\to\mathrm{Spec}\,\mathbb Z$. The points over a prime $p$ are the primes of $\mathbb Z[i]$ that contain $p$, which correspond to the primes of $\mathbb Z[i]/(p)$. So the fibre is the spectrum of $\mathbb F_p[x]/(x^2+1)$, a ring with $p^2$ elements whose shape depends on $p$:

- $p=2$: $x^2+1=(x+1)^2$, so the fibre is a double point;
- $p=5$: $x^2+1=(x-2)(x-3)$, so the fibre is two points;
- $p=3$: $x^2+1$ has no root, so the fibre is one point whose residue field has $9$ elements.

![The fibres of the spectrum of the Gaussian integers over the first primes. Two dots: two points; a ringed dot: a double point; a square: one point with a residue field of p squared elements](../../../figures/geometry/algebraic-geometry/gaussian-integers-over-primes.svg)

The splitting of primes in the [Gaussian integers](../../number-theory/algebraic-number-theory/gaussian-integers.md) thus looks like a curve covering a line twice, with a tangency over $2$. As with the parabola, each fibre has total size $2$ when it is counted by the dimension over $\mathbb F_p$.

## Common mistakes and where it leads

- **Identifying a scheme with its set of points.** $\mathrm{Spec}\,k$ and $\mathrm{Spec}\,k[x]/(x^2)$ have the same space and different sheaves.
- **Using maximal ideals alone.** The preimage of a maximal ideal need not be maximal: under $\mathbb Z\to\mathbb Q$ the ideal $(0)$ pulls back to $(0)$. Preimages of primes are prime, so $\mathrm{Spec}$ is a functor.
- **Expecting a Hausdorff space.** In $\mathrm{Spec}\,\mathbb Z$ the point $(0)$ belongs to every nonempty open set.

Classical [affine varieties](affine-varieties.md) correspond to the spectra of their coordinate rings. Gluing affine schemes produces projective space over any ring, and allows one equation to be studied over $\mathbb Q$ and modulo all primes at the same time, which is the point of view of *arithmetic geometry*.

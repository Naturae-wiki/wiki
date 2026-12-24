---
id: topology/general-topology/compactness
title: "Compactness"
summary: "Every open cover has a finite part that still covers, a form of finiteness, up to Tychonoff's theorem."
prerequisites: [topology/general-topology/subspaces-products-and-quotients, real-analysis/metric-spaces/compact-metric-spaces]
tags: [topology, compactness, open-covers]
aliases: [compattezza, spazi compatti, teorema di Tychonoff]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter Compactness (topology/compactness.tex): open covers, closed subsets, images, product of two spaces, closed and bounded sets in Euclidean space."
  - title: "Tychonoff's theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tychonoff%27s_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement for arbitrary families, equivalence with the axiom of choice, derivation from the Alexander subbase theorem."
---
On a finite set, many arguments are easy: a function has a maximum, and finitely many positive numbers have a positive minimum. On an infinite space these conclusions can fail. Compactness is the property that rescues them. Suppose you know something near each point, with a neighbourhood that depends on the point. In a compact space finitely many of these neighbourhoods are enough to cover everything, so local information becomes global. The definition mentions only open sets, and so it makes sense without any distance.

## The definition

An **open cover** of a topological space $X$ is a family $(U_i)_{i\in I}$ of open sets with $\bigcup_iU_i=X$. The space $X$ is **compact** if every open cover has a finite **subcover**, that is, finitely many indices $i_1,\dots,i_n$ with $U_{i_1}\cup\dots\cup U_{i_n}=X$. A subset $K\subseteq X$ is compact if it is so as a subspace; equivalently, each family of open sets of $X$ whose union contains $K$ has a finite subfamily whose union contains $K$. Some authors also require the Hausdorff property. Here we do not.

Finite spaces are compact. The line $\mathbb R$ is not, since finitely many of the intervals $(-n,n)$ cover only a bounded set. For metric spaces compactness is equivalent to the existence of a convergent subsequence for each sequence, as the page on [compact metric spaces](../../real-analysis/metric-spaces/compact-metric-spaces.md) explains.

**Theorem.** The interval $[0,1]$ is compact.

*Proof.* Let $(U_i)$ be a cover by open sets of $\mathbb R$. Let $S$ be the set of $x\in[0,1]$ such that $[0,x]$ is covered by finitely many $U_i$. Then $0\in S$; let $s=\sup S$. Some $U_j$ contains $s$, hence contains $(s-\varepsilon,s+\varepsilon)$ for some $\varepsilon>0$. There is $x\in S$ with $x>s-\varepsilon$. A finite family covering $[0,x]$, together with $U_j$, covers $[0,y]$ for every $y\in[0,1]$ with $y<s+\varepsilon$. So $s\in S$. If $s<1$, a point $y\in[0,1]$ with $s<y<s+\varepsilon$ would belong to $S$, against the choice of $s$. Hence $s=1$ and $1\in S$. $\square$

## A cover worked out

Cover $(0,1]$ by the sets, open in $(0,1]$,

$$
V_1=\left(\tfrac13,1\right],\qquad V_n=\left(\tfrac1{n+2},\tfrac1n\right)\quad(n\ge2).
$$

The number $\frac1{n+1}$ lies in $V_n$ and in no other set of the list, because $\frac1{m+2}<\frac1{n+1}<\frac1m$ forces $m=n$. So no $V_n$ can be removed: there is no finite subcover, and not even a smaller one. The space $(0,1]$ is not compact.

Now add the missing point and one set around it, $W=[0,\frac1{10})$. The sets $W,V_1,V_2,\dots$ cover $[0,1]$, and the theorem promises a finite subcover. Indeed $V_1\cup\dots\cup V_9=(\frac1{11},1]$, and since $\frac1{11}<\frac1{10}$, the ten sets $W,V_1,\dots,V_9$ suffice. All ten are needed, since $\frac12,\frac13,\dots,\frac1{10}$ lie each in just one of them and $0$ lies only in $W$. Adding a single point has made the difference, because any open set around $0$ swallows all but finitely many $V_n$.

![The finite subcover of the closed unit interval. Each bar is one open set: $W$ in red, then $V_1$ to $V_9$ in blue. The dots mark the points $1/(n+1)$, each covered by the single set $V_n$.](../../../figures/topology/general-topology/finite-subcover.svg)

## What compactness gives

**Closed subsets.** *A closed subset $C$ of a compact space $X$ is compact.* Given open sets of $X$ that cover $C$, add the open set $X\setminus C$ to obtain a cover of $X$. Take a finite subcover and discard $X\setminus C$: what remains covers $C$. $\square$

**Images.** *If $f:X\to Y$ is continuous and $X$ is compact, $f(X)$ is compact.* If open sets $V_i$ of $Y$ cover $f(X)$, the sets $f^{-1}(V_i)$ cover $X$. Finitely many suffice, and the corresponding $V_i$ cover $f(X)$. $\square$

**Compact sets in Hausdorff spaces are closed.** Let $K\subseteq Y$ be compact, $Y$ Hausdorff, and $y\notin K$. For each $k\in K$ choose disjoint open sets $A_k\ni k$ and $B_k\ni y$. Finitely many $A_{k_1},\dots,A_{k_n}$ cover $K$, and $B=B_{k_1}\cap\dots\cap B_{k_n}$ is an open neighbourhood of $y$ disjoint from $K$. So $Y\setminus K$ is open. $\square$

Together these give a useful criterion.

**Theorem.** A continuous bijection $f:X\to Y$ from a compact space to a Hausdorff space is a homeomorphism.

*Proof.* We show that $f^{-1}$ is continuous, that is, $f(C)$ is closed for each closed $C\subseteq X$. Such a $C$ is compact, so $f(C)$ is compact, hence closed in $Y$. $\square$

Compactness cannot be dropped: the map from $[0,1)$ onto the circle seen in [continuous maps and homeomorphisms](continuous-maps-and-homeomorphisms.md) is a continuous bijection onto a Hausdorff space whose inverse is not continuous.

## Products and Tychonoff's theorem

**Theorem.** If $X$ and $Y$ are compact, so is $X\times Y$ with the [product topology](subspaces-products-and-quotients.md).

*Proof.* Let $\mathcal W$ be an open cover of $X\times Y$ and fix $x\in X$. For each $y\in Y$ there is a rectangle $A_y\times B_y$, with $A_y\ni x$ and $B_y\ni y$ open, contained in some member of $\mathcal W$. The sets $B_y$ cover $Y$, so finitely many $B_{y_1},\dots,B_{y_n}$ do. Put $N_x=A_{y_1}\cap\dots\cap A_{y_n}$, an open neighbourhood of $x$. The strip $N_x\times Y$ is covered by the $n$ rectangles, hence by $n$ members of $\mathcal W$. Now the sets $N_x$ cover $X$, and finitely many suffice; the corresponding strips cover $X\times Y$, each using finitely many members of $\mathcal W$. $\square$

For $a<b$ the interval $[a,b]$ is homeomorphic to $[0,1]$, so it is compact. By induction the box $[a_1,b_1]\times\dots\times[a_n,b_n]$ is compact. A closed bounded subset of $\mathbb R^n$ is closed in such a box, so it is compact. Conversely a compact subset of $\mathbb R^n$ is closed, because $\mathbb R^n$ is Hausdorff, and bounded, because finitely many balls centred at the origin cover it. This is the Heine-Borel theorem.

**Tychonoff's theorem.** The product of any family $(X_i)_{i\in I}$ of compact spaces, finite or infinite, is compact in the product topology.

We derive it from a result that we do not prove here, the *Alexander subbase theorem*. Suppose that $\mathcal S$ is a family of open sets whose finite intersections form a basis. If every cover by members of $\mathcal S$ has a finite subcover, the space is compact.

*Proof from Alexander's theorem.* If some factor is empty, so is the product. Otherwise take for $\mathcal S$ the sets $\pi_i^{-1}(U)$ with $i\in I$ and $U$ open in $X_i$. Let $\mathcal C\subseteq\mathcal S$ be a family with no finite subfamily covering the product. For each $i$ let $\mathcal C_i$ be the family of open $U\subseteq X_i$ with $\pi_i^{-1}(U)\in\mathcal C$. If $\mathcal C_i$ covered $X_i$, finitely many of its members would do so, and their preimages would cover the product, against the assumption. So we can choose $x_i\in X_i$ outside every member of $\mathcal C_i$. The point $(x_i)_{i\in I}$ lies in no member of $\mathcal C$, so $\mathcal C$ is not a cover. $\square$

Choosing all the $x_i$ at once uses the [axiom of choice](../../mathematical-logic/set-theory/axiom-of-choice.md). This is unavoidable: the general theorem is equivalent to that axiom.

## Common mistakes

- **Exhibiting one finite cover.** Every space has one, namely $\{X\}$. The condition concerns *every* open cover.
- **Using "closed and bounded" outside $\mathbb R^n$.** An infinite set with all distances between distinct points equal to 1 is closed and bounded in itself, but the cover by single points has no finite subcover.
- **Forgetting the Hausdorff hypothesis.** On $\{a,b\}$ with open sets $\varnothing,\{a\},\{a,b\}$, the subset $\{a\}$ is compact but not closed.
- **Taking the wrong topology on infinite products.** If all products of open sets are declared open, $\{0,1\}^{\mathbb N}$, with $\{0,1\}$ discrete, becomes discrete and infinite, so it is not compact.

## Where it leads

Compact Hausdorff spaces have many continuous functions, as *separation axioms and Urysohn's lemma* shows. For families of functions, compactness is described by the [Arzelà-Ascoli theorem](../../real-analysis/metric-spaces/arzela-ascoli-theorem.md). In logic, the [compactness theorem](../../mathematical-logic/model-theory/compactness-theorem.md) takes its name from this property.

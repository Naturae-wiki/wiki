---
id: topology/general-topology/topological-spaces
title: "Topological spaces"
summary: "Continuity without distance: open sets, bases, closure and the topologies a set can carry."
prerequisites: [real-analysis/metric-spaces/metric-spaces, discrete-mathematics/logic-and-proof/sets-relations-and-functions]
tags: [topology, open-sets, closure]
aliases: [spazi topologici, topologia generale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter Topological spaces (topology/top-more.tex): axioms, discrete and trivial topologies, closure, Hausdorff spaces, bases."
---
To say that a function is continuous we usually measure distances: points that are close must have images that are close. Yet two different ways of measuring distance in the plane, along a straight line or along the streets of a grid, give the same continuous functions. What they share is the list of **open sets**, the sets in which every point has some room around it. A topological space keeps that list and throws the distance away. The gain is twofold: arguments become shorter, and they also apply to spaces where no natural distance exists.

## The axioms

A **topology** on a set $X$ is a family $\mathcal T$ of subsets of $X$, called the **open sets**, such that

1. $\varnothing\in\mathcal T$ and $X\in\mathcal T$;
2. the union of any subfamily of $\mathcal T$, finite or infinite, belongs to $\mathcal T$;
3. the intersection of two sets of $\mathcal T$, and hence by induction of finitely many, belongs to $\mathcal T$.

The pair $(X,\mathcal T)$ is a **topological space**. An open set containing a point $x$ is called an open neighbourhood of $x$.

The model is a [metric space](../../real-analysis/metric-spaces/metric-spaces.md) $(X,d)$, where $U$ is open if for each $x\in U$ there is $r>0$ with $B(x,r)\subseteq U$. Let us check the axioms. The first is immediate: the empty set has no point to test, and $X$ contains every ball. If $x$ lies in a union of open sets, it lies in one of them, and the ball that works there works for the union. If $x\in U\cap V$, take radii $r$ for $U$ and $s$ for $V$; the ball of radius $\min(r,s)$ lies in both.

The last step explains the word *finitely*. The minimum of infinitely many positive radii may fail to exist, and the infimum may be zero. In fact

$$
\bigcap_{n=1}^{\infty}\left(-\frac1n,\frac1n\right)=\{0\},
$$

an intersection of open intervals that is not open in $\mathbb R$.

## Examples, large and small

Every set $X$ carries at least two topologies: the **discrete** one, in which every subset is open, and the **trivial** one, $\{\varnothing,X\}$. They coincide when $X$ has at most one point. A topology is called **finer** than another if it contains all the open sets of the other; the discrete topology is the finest and the trivial one the coarsest.

Finite sets make good tests. On $X=\{a,b,c\}$ consider

$$
\mathcal T=\{\varnothing,\{a\},\{a,b\},\{a,c\},X\}.
$$

Here $\{a,b\}\cup\{a,c\}=X$ and $\{a,b\}\cap\{a,c\}=\{a\}$, and the other unions and intersections involve nested sets, so $\mathcal T$ is a topology. The family $\{\varnothing,\{a\},\{b\},X\}$ is not, because the union $\{a,b\}$ is missing. The family $\{\varnothing,\{a,b\},\{b,c\},X\}$ is not either, because the intersection $\{b\}$ is missing. Checking by computer all families of subsets shows that a set with two points carries 4 topologies and a set with three points 29.

![Three families of subsets of $\{a,b,c\}$; the empty set and the whole set always belong to the family. Left: a topology. Centre: not a topology, since the union of $\{a\}$ and $\{b\}$ is missing. Right: not a topology, since the intersection $\{b\}$ is missing.](../../../figures/topology/general-topology/three-families-of-subsets.svg)

On an infinite set, the **cofinite topology** declares open the empty set and the sets with finite complement. A union of nonempty ones has an even smaller complement, and the complement of $U\cap V$ is the union of two finite sets.

## Bases

Listing all open sets is rarely practical. A **basis** of $\mathcal T$ is a subfamily $\mathcal B\subseteq\mathcal T$ such that every open set is a union of members of $\mathcal B$. The balls are a basis of a metric space, and the open intervals with rational endpoints are a basis of $\mathbb R$: a countable description of an uncountable topology.

**Proposition.** Let $\mathcal B$ be a family of subsets of $X$ such that

- the union of $\mathcal B$ is $X$;
- if $x\in B_1\cap B_2$ with $B_1,B_2\in\mathcal B$, there is $B_3\in\mathcal B$ with $x\in B_3\subseteq B_1\cap B_2$.

Then the unions of members of $\mathcal B$ form a topology, with basis $\mathcal B$.

*Proof.* The empty union is $\varnothing$, and $X$ is a union by the first condition. A union of unions is a union. For intersections, let $U$ and $V$ be unions of members of $\mathcal B$ and let $x\in U\cap V$. There are $B_1,B_2\in\mathcal B$ with $x\in B_1\subseteq U$ and $x\in B_2\subseteq V$. The second condition gives $B_x\in\mathcal B$ with $x\in B_x\subseteq B_1\cap B_2\subseteq U\cap V$. The union of the sets $B_x$, as $x$ runs over $U\cap V$, is exactly $U\cap V$. $\square$

## Closed sets, closure and interior

A set $C\subseteq X$ is **closed** if $X\setminus C$ is open. By [De Morgan's laws](../../discrete-mathematics/logic-and-proof/sets-relations-and-functions.md), arbitrary intersections and finite unions of closed sets are closed. Therefore each $A\subseteq X$ has a smallest closed set containing it, the **closure** $\overline A$, which is the intersection of all closed sets containing $A$. Dually, the **interior** of $A$ is the union of all open sets contained in $A$.

**Proposition.** A point $x$ belongs to $\overline A$ if and only if every open neighbourhood of $x$ meets $A$.

*Proof.* We prove that the two negations are equivalent. If $x\notin\overline A$, then $X\setminus\overline A$ is an open neighbourhood of $x$ that does not meet $A$. Conversely, if an open $U\ni x$ does not meet $A$, then $X\setminus U$ is a closed set containing $A$, so it contains $\overline A$, and $x\notin\overline A$. $\square$

**Worked example.** In the topology $\mathcal T$ above the closed sets are the complements $X,\{b,c\},\{c\},\{b\},\varnothing$. The only closed set containing $a$ is $X$, so $\overline{\{a\}}=X$, while $\overline{\{b\}}=\{b\}$. The interior of $\{b,c\}$ is empty. The proposition agrees: the neighbourhoods of $b$ are $\{a,b\}$ and $X$, both contain $a$, and so $b\in\overline{\{a\}}$. On the real line the same test gives $\overline{(0,1)}=[0,1]$ and $\overline{\mathbb Q}=\mathbb R$.

## When a topology comes from a distance

A space is **Hausdorff** if any two distinct points have disjoint open neighbourhoods. Metric spaces are Hausdorff: for $x\ne y$ and $r=d(x,y)/2$, a point $z$ in both $B(x,r)$ and $B(y,r)$ would give $d(x,y)\le d(x,z)+d(z,y)<2r=d(x,y)$, which is impossible. So a space that is not Hausdorff cannot come from any distance. Our $\mathcal T$ is an example, since each neighbourhood of $b$ contains $a$.

Limits show what is lost. Say that $x_n\to x$ if each open neighbourhood of $x$ contains all $x_n$ from some index on. In $\mathcal T$ the constant sequence $a,a,a,\dots$ converges to $a$, but also to $b$ and to $c$. In a Hausdorff space limits are unique, because the terms cannot eventually lie in two disjoint sets.

## Common mistakes

- **Treating closed as the opposite of open.** In $\mathbb R$ the set $[0,1)$ is neither; $\varnothing$ and $X$ are both.
- **Asking whether a set is open without naming the space.** The set $[0,1)$ is not open in $\mathbb R$, but it is open in $[0,2]$ with its own distance.
- **Describing closure through sequences in every space.** This is correct in metric spaces. In a general space a point can lie in $\overline A$ without being the limit of a sequence in $A$, so the test with neighbourhoods is the safe one.

## Where it leads

Open sets are what is needed to define [continuous maps and homeomorphisms](continuous-maps-and-homeomorphisms.md), to [restrict, multiply and glue spaces](subspaces-products-and-quotients.md), and to express two global properties, [connectedness](connectedness.md) and [compactness](compactness.md). Asking for the Hausdorff property and a little more leads to *separation axioms and Urysohn's lemma*, and spaces that look locally like $\mathbb R^n$ are the [manifolds](../../geometry/differential-geometry/manifolds.md) of differential geometry.

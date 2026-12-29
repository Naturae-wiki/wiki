---
id: topology/general-topology/separation-axioms-and-urysohns-lemma
title: "Separation axioms and Urysohn's lemma"
summary: "How well open sets tell points and closed sets apart, and continuous functions built from them."
prerequisites: [topology/general-topology/compactness]
tags: [general-topology, separation]
aliases: ["Assiomi di separazione", "Lemma di Urysohn"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter on properties of spaces: Hausdorff spaces, metric spaces are Hausdorff, Hausdorff implies T1. It does not treat Urysohn's lemma, proved in full here."
  - title: "Urysohn's lemma"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Urysohn%27s_lemma"
    license: "CC-BY-SA-4.0"
    note: "Checked: definition of normal space, the lemma and its converse, proof by sets indexed by dyadic fractions, normality of metric and compact Hausdorff spaces."
---

In a metric space, two different points have some distance between them, and small balls around them do not meet. A general [topological space](topological-spaces.md) has no distances, and its open sets may be too few to tell two points apart. The separation axioms are a scale that measures how well the open sets do this job. High enough on the scale something remarkable happens: from open sets alone one can build real-valued continuous functions, as if a kind of distance had come back.

## The axioms

Let $X$ be a topological space. A **neighbourhood** of a set is here an open set containing it.

- **T1**: for any $x\ne y$ there is an open set containing $x$ and not $y$. Equivalently, every one-point set is closed.
- **T2**, or **Hausdorff**: any $x\neq y$ have disjoint neighbourhoods.
- **Regular**: a point $x$ and a closed set $C$ with $x\notin C$ have disjoint neighbourhoods. **T3** means regular and T1.
- **Normal**: any two disjoint closed sets have disjoint neighbourhoods. **T4** means normal and T1.

The equivalence in T1: if $\{y\}$ is closed, its complement is an open set containing each $x\ne y$ and not $y$. Conversely, given T1, the complement of $\{y\}$ is the union of open sets, one for each $x\neq y$, that miss $y$, so it is open.

Since points are closed in a T1 space, T4 implies T3, T3 implies T2, and T2 implies T1. The words "regular" and "normal" alone are weaker: a set with two points whose open sets are $\varnothing$ and the whole space is normal, because no two non-empty closed sets are disjoint, but it is not even T1. Some books include T1 in the words "regular" and "normal", so one should check the convention.

**T1 but not T2.** On an infinite set take as open sets $\varnothing$ and the sets with finite complement. Points are closed. Two non-empty open sets always meet, since the union of their complements is finite. So no two points have disjoint neighbourhoods.

## Normality in other words

**Lemma.** $X$ is normal if and only if, whenever $C$ is closed, $W$ is open and $C\subseteq W$, there is an open $V$ with
$$
C\subseteq V\subseteq\overline V\subseteq W .
$$

*Proof.* Let $X$ be normal. The closed sets $C$ and $D=X\setminus W$ are disjoint, so there are disjoint open $V\supseteq C$ and $V'\supseteq D$. The closed set $X\setminus V'$ contains $V$, hence $\overline V\subseteq X\setminus V'\subseteq W$. Conversely, let $C,D$ be closed and disjoint. Apply the condition with $W=X\setminus D$: then $V$ and $X\setminus\overline V$ are disjoint neighbourhoods of $C$ and $D$. $\blacksquare$

Two large families are normal.

**Metric spaces.** For a non-empty set $A$ let $d(x,A)=\inf_{a\in A}d(x,a)$. This function is continuous, because $|d(x,A)-d(y,A)|\le d(x,y)$, and it vanishes exactly on $\overline A$. If $A$ and $B$ are closed, disjoint and non-empty, the sets $\{d(x,A)<d(x,B)\}$ and $\{d(x,B)<d(x,A)\}$ are open, disjoint, and contain $A$ and $B$. If one of them is empty, use $\varnothing$ and $X$.

**Compact Hausdorff spaces.** Let $A,B$ be closed and disjoint in a [compact](compactness.md) Hausdorff space; then both are compact, and we may assume both are non-empty. Fix $a\in A$. For each $b\in B$ choose disjoint open sets $P_b\ni a$ and $Q_b\ni b$. Finitely many $Q_b$ cover $B$. Let $V_a$ be their union and $U_a$ the intersection of the corresponding $P_b$. These are open and disjoint, with $a\in U_a$ and $B\subseteq V_a$. Now let $a$ vary: finitely many $U_a$ cover $A$. Their union and the intersection of the corresponding $V_a$ are disjoint neighbourhoods of $A$ and $B$.

## Urysohn's lemma

**Theorem.** Let $X$ be normal and let $A,B\subseteq X$ be closed and disjoint. There is a continuous $f:X\to[0,1]$ with $f=0$ on $A$ and $f=1$ on $B$.

*Proof.* The plan is to build open sets $U_r$ that grow with $r$, like the regions below a given height on a map, and to read $f$ from them.

*Step 1: the sets.* Let $D$ be the set of dyadic fractions $k/2^n$ in $[0,1]$. We construct open sets $U_r$, $r\in D$, such that
$$
A\subseteq U_r\subseteq X\setminus B,\qquad \overline{U_r}\subseteq U_s\ \text{ whenever } r<s .
$$
Put $U_1=X\setminus B$. By the lemma there is an open $U_0$ with $A\subseteq U_0\subseteq\overline{U_0}\subseteq U_1$. Suppose the sets are found for the multiples of $2^{-n}$. For odd $k$, the fraction $r=k/2^{n+1}$ lies between the neighbours $r'=(k-1)/2^{n+1}$ and $r''=(k+1)/2^{n+1}$, which are multiples of $2^{-n}$. Since $\overline{U_{r'}}\subseteq U_{r''}$, the lemma gives an open $U_r$ with $\overline{U_{r'}}\subseteq U_r\subseteq\overline{U_r}\subseteq U_{r''}$. The inclusions between all pairs of the new list follow by going through consecutive terms. By induction all $U_r$ are defined.

*Step 2: the function.* Let
$$
f(x)=\inf\{r\in D: x\in U_r\},\qquad f(x)=1\ \text{ if there is no such } r .
$$
On $A$ we have $x\in U_0$, so $f=0$. On $B$ the point lies in no $U_r$, so $f=1$.

*Step 3: continuity.* It suffices that $\{f<t\}$ and $\{f>t\}$ are open for each real $t$, because intersections of such sets give the preimages of open intervals. For $t\le1$,
$$
\{f<t\}=\bigcup_{r\in D,\ r<t}U_r ,
$$
since an infimum is below $t$ exactly when some element is. This is open; for $t>1$ the set is $X$. For $0\le t<1$ we claim
$$
\{f>t\}=\bigcup_{r\in D,\ r>t}\big(X\setminus\overline{U_r}\big).
$$
If $f(x)>t$, choose dyadic $s<r$ in the interval $(t,f(x))$. Then $x\notin U_r$; as $\overline{U_s}\subseteq U_r$, also $x\notin\overline{U_s}$, and $s>t$. Conversely, if $x\notin\overline{U_r}$ with $r>t$, then $x\notin U_s$ for every $s\le r$, so $f(x)\ge r>t$. The union is open. For $t<0$ the set is $X$, for $t\ge1$ it is empty. $\blacksquare$

![Three of the nested open sets between a closed set $A$ and the complement of a closed set $B$. The function $f$ is at most $r$ inside $U_r$.](../../../figures/topology/general-topology/nested-open-sets.svg)

**Converse.** If such a function exists for $A$ and $B$, the open sets $\{f<\frac12\}$ and $\{f>\frac12\}$ separate them. So the conclusion of the lemma characterizes normal spaces.

## Worked example: a function between two sets on the line

In a metric space a formula replaces the construction:
$$
f(x)=\frac{d(x,A)}{d(x,A)+d(x,B)},
$$
for $A,B$ closed, disjoint and non-empty. The denominator is never zero, because a point at distance $0$ from both would lie in both. Take $X=\mathbb R$, $A=[-1,0]$ and $B=\{2\}\cup[5,6]$.

- At $x=1$: $d(x,A)=1$, $d(x,B)=1$, so $f=\frac12$.
- At $x=\frac12$: $f=\frac{1/2}{1/2+3/2}=\frac14$.
- At $x=3$: $d(x,A)=3$, $d(x,B)=1$, so $f=\frac34$.
- At $x=-3$: $d(x,A)=2$, $d(x,B)=5$, so $f=\frac27$.

On $[0,2]$ the formula gives $\frac{x}{x+(2-x)}=\frac x2$, a straight ramp. The value $\frac34$ at $3$ shows that $f$ need not increase as one moves away from $A$: it descends between the two parts of $B$.

**Normality dropped.** Take $\mathbb R$ with the finite-complement topology above. The sets $\{0\}$ and $\{1\}$ are closed and disjoint. If $f:X\to[0,1]$ is continuous, with $f(0)=0$ and $f(1)=1$, then $\{f<\frac12\}$ and $\{f>\frac12\}$ would be disjoint non-empty open sets, which do not exist. So the lemma fails here.

## Common mistakes and where it leads

- *Reading too much in the values.* The lemma gives $A\subseteq f^{-1}(0)$, and the inclusion may be strict. In a metric space the formula above gives equality; in general, equality forces $A=\bigcap_{n\ge1}\{f<\frac1n\}$, so $A$ must be a countable intersection of open sets. This can fail: to an uncountable set of isolated points add a point $q$ whose neighbourhoods are the sets containing $q$ with finite complement. The space is compact and Hausdorff, hence normal, but a countable intersection of neighbourhoods of $q$ misses at most countably many points, so it is never $\{q\}$.
- *Expecting normality to pass to subspaces.* Closed subspaces of a normal space are normal, since their closed sets are closed in the whole space. For arbitrary subspaces the property can fail. Add to a non-normal space $Y$ one point $p$, and let the open sets be those of $Y$ and the whole of $Y\cup\{p\}$. Every non-empty closed set contains $p$, so $Y\cup\{p\}$ is normal, although its subspace $Y$ is not. By contrast, T1 and T2 do [pass to subspaces](subspaces-products-and-quotients.md).
- *Asking only that the sets be disjoint.* The intervals $(0,1)$ and $(1,2)$ of $\mathbb R$ are disjoint, but a [continuous](continuous-maps-and-homeomorphisms.md) function equal to $0$ on one and $1$ on the other would need two values at $1$. The sets must be closed.

The lemma is the main step in extending continuous functions from closed subsets (*Tietze's theorem*), in building *partitions of unity*, and in the theorems that recognise which spaces come from a metric.

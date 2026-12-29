---
id: functional-analysis/banach-spaces/hahn-banach-theorem
title: "Hahn-Banach theorem"
summary: "Extending linear functionals without increasing their norm, and separating convex sets by hyperplanes."
prerequisites: [functional-analysis/banach-spaces/bounded-linear-maps, mathematical-logic/set-theory/axiom-of-choice]
tags: [functional-analysis, linear-functionals, convexity]
aliases: [Teorema di Hahn-Banach, Teorema di estensione di Hahn-Banach]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/set-theory/zorn-lemma.tex: supports only the statement and use of Zorn's lemma; the theorem itself is proved in the page"
  - title: "Hahn–Banach theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hahn%E2%80%93Banach_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked in words, not formula by formula: extension dominated by a sublinear function, extension with the same norm (real and complex), separation of disjoint convex sets when one is open."
---

Suppose a measurement is defined on part of a space: a linear functional known on a subspace, with a bound on how large its values can be. Can it be extended to the whole space, still linear and with the same bound? The Hahn-Banach theorem says yes. The extension is built one dimension at a time, and at each step there is an interval of admissible values that turns out not to be empty. The theorem guarantees that a normed space has enough continuous functionals to tell its vectors apart, and in geometric form that disjoint convex sets can often be put on opposite sides of a hyperplane.

## The statement

Let $X$ be a real vector space. A function $p\colon X\to\mathbb R$ is **sublinear** if $p(x+y)\le p(x)+p(y)$ and $p(tx)=t\,p(x)$ for all $x,y\in X$ and $t\ge0$. Every norm is sublinear, and so is every multiple $M\|\cdot\|$ with $M\ge0$.

**Theorem (Hahn-Banach).** Let $p$ be sublinear on the real vector space $X$, let $V\subseteq X$ be a subspace and $f\colon V\to\mathbb R$ a linear functional with $f(v)\le p(v)$ for all $v\in V$. Then there is a linear functional $F\colon X\to\mathbb R$ with $F=f$ on $V$ and $F(x)\le p(x)$ for all $x\in X$.

No topology, completeness or dimension is assumed.

## Proof: one more dimension

Let $x_0\notin V$. A linear extension of $f$ to $V+\mathbb Rx_0$ is fixed by the number $a=F(x_0)$, through $F(v+tx_0)=f(v)+ta$. We need

$$
f(v)+ta\le p(v+tx_0)\qquad\text{for all }v\in V,\ t\in\mathbb R .
$$

For $t=0$ this is the hypothesis. For $t>0$ divide by $t$ and write $w=v/t$; for $t<0$ divide by $-t$ and write $u=v/(-t)$. The condition becomes

$$
f(u)-p(u-x_0)\le a\le p(w+x_0)-f(w)\qquad\text{for all }u,w\in V .
$$

Such an $a$ exists if every left side is at most every right side. This is true, since

$$
f(u)+f(w)=f(u+w)\le p(u+w)=p\bigl((u-x_0)+(w+x_0)\bigr)\le p(u-x_0)+p(w+x_0) .
$$

So the supremum of the left sides is finite and not larger than the infimum of the right sides, and any $a$ between them works.

**From one dimension to all.** Consider the pairs $(W,g)$ where $W\supseteq V$ is a subspace and $g$ is a linear extension of $f$ to $W$ with $g\le p$. Order them by $(W,g)\preceq(W',g')$ if $W\subseteq W'$ and $g'=g$ on $W$. The set is not empty, as it contains $(V,f)$. Given a nonempty chain, the union of its subspaces is a subspace, because any two vectors of the union lie in a common member; the functionals agree where they overlap, so they define one linear functional on the union, still dominated by $p$. This is an upper bound of the chain. By Zorn's lemma, equivalent to the [axiom of choice](../../mathematical-logic/set-theory/axiom-of-choice.md), there is a maximal pair $(W,F)$. If $W\ne X$, the first step would extend $F$ to a larger subspace, against maximality. Hence $W=X$. $\square$

## Extensions with the same norm

**Corollary.** Let $X$ be a real [normed space](normed-and-banach-spaces.md), $V$ a subspace and $f$ a [bounded linear functional](bounded-linear-maps.md) on $V$. There is a bounded linear $F$ on $X$ extending $f$ with $\|F\|=\|f\|$.

*Proof.* Take $p(x)=\|f\|\,\|x\|$. The theorem gives $F(x)\le\|f\|\,\|x\|$. Applied to $-x$ it gives $-F(x)\le\|f\|\,\|x\|$, so $|F(x)|\le\|f\|\,\|x\|$ and $\|F\|\le\|f\|$. Since $F$ extends $f$, also $\|F\|\ge\|f\|$. $\square$

The corollary holds over $\mathbb C$ too: one extends the real part $u$ of $f$ as above and puts $F(x)=U(x)-\uI\,U(\uI x)$, with $U$ the extension. This $F$ is complex linear and extends $f$. If $F(x)\neq0$, choose $\theta$ with $e^{\uI\theta}F(x)=|F(x)|$; then $|F(x)|=F(e^{\uI\theta}x)=U(e^{\uI\theta}x)\le\|f\|\,\|x\|$.

**Enough functionals.** For every $x_0\neq0$ in $X$ there is $F$ with $\|F\|=1$ and $F(x_0)=\|x_0\|$: extend $f(tx_0)=t\|x_0\|$ from the line through $x_0$. So if $F(x)=F(y)$ for every bounded functional, then $x=y$.

## A worked example

In $\mathbb R^2$ with $\|(x,y)\|_1=|x|+|y|$, let $V$ be the first axis and $f(x,0)=x$, so $\|f\|=1$. Take $x_0=(0,1)$. The admissible values $a=F(0,1)$ satisfy

$$
u-(|u|+1)\le a\le(|w|+1)-w\qquad\text{for all }u,w\in\mathbb R .
$$

The largest left side is $-1$, for $u\ge0$, and the smallest right side is $1$, for $w\ge0$. So $F(x,y)=x+ay$ works exactly when $-1\le a\le1$. As a check, $|x+ay|\le|x|+|a||y|\le\|(x,y)\|_1$ for these $a$, while $a=2$ gives $F(0,1)=2$ on a vector of norm $1$.

The extension is therefore not unique in general. With the Euclidean norm instead, $\|F\|=\sqrt{1+a^2}$, so norm $1$ forces $a=0$. The figure shows the geometry: the line $F=1$ must pass through $(1,0)$ without entering the interior of the unit ball. At a corner of the diamond there are many such lines; at a point of the circle there is one, the tangent.

![Lines $x+ay=1$ through the point $(1,0)$. Left, the ball of $\|\cdot\|_1$ with the lines for $a=-1,0,0.5,1$; right, the Euclidean ball with the only admissible line, $a=0$.](../../../figures/functional-analysis/banach-spaces/supporting-lines.svg)

## Separating convex sets

**Theorem.** Let $A$ and $B$ be disjoint nonempty convex subsets of a real normed space $X$, with $A$ open. There are a bounded linear functional $F\neq0$ and a number $c$ with $F(a)<c\le F(b)$ for all $a\in A$, $b\in B$.

*Proof.* Pick $a_0\in A$, $b_0\in B$, put $x_0=b_0-a_0$ and $C=A-B+x_0$. The set $C$ is convex, open (a union of translates of $A$) and contains $0$. It does not contain $x_0$, because $A\cap B=\varnothing$. Define $p(x)=\inf\{t>0: x/t\in C\}$.

This $p$ is sublinear. Homogeneity is clear from the definition. If $x/s\in C$ and $y/t\in C$, then $(x+y)/(s+t)$ is the convex combination of $x/s$ and $y/t$ with weights $s/(s+t)$ and $t/(s+t)$, so it lies in $C$ and $p(x+y)\le s+t$; take infima. If $C$ contains the ball of radius $r$ about $0$, then $p(x)\le\|x\|/r$. Moreover $p<1$ on $C$, as $C$ is open, and $p(x_0)\ge1$: if $x_0/t\in C$ with $t<1$, convexity with $0$ would give $x_0\in C$.

On $\mathbb Rx_0$ let $f(tx_0)=t$. Then $f\le p$, for $t>0$ because $p(tx_0)=t\,p(x_0)\ge t$, for $t\le0$ because $p\ge0$. Extend to $F\le p$. From $F(x)\le\|x\|/r$ and the same for $-x$, $F$ is bounded. For $a\in A$, $b\in B$ we have $F(a)-F(b)+1=F(a-b+x_0)<1$, so $F(a)<F(b)$. Let $c=\sup_AF$; then $F(a)\le c\le F(b)$. The value $c$ is not attained on $A$: since $F(x_0)=1$ and $A$ is open, $a+\varepsilon x_0\in A$ for small $\varepsilon>0$, with a larger value of $F$. $\square$

Convexity is needed. In the plane, the open ring $1<|x|<2$ and the point $0$ are disjoint, but a functional $F\ne0$ takes on the ring every value between $-2\|F\|$ and $2\|F\|$, both positive and negative ones, so no $c$ separates the ring from $F(0)=0$.

## Common mistakes

- Expecting the extension to be unique or to be given by a formula. The proof by Zorn's lemma shows existence.
- Applying the statement to maps with values in an arbitrary normed space. The proof orders the values of $f$, so it is about functionals.
- Asking for strict separation of any two closed convex sets. The sets $y\le0$ and $\{x>0,\ y\ge1/x\}$ in the plane are closed, convex and disjoint, yet at distance zero.

The theorem is the starting point for *dual spaces and weak convergence*. The algebraic side, without norms, is in [dual spaces](../../algebra/linear-algebra/dual-spaces.md).

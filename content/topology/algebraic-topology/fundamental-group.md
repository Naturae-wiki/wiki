---
id: topology/algebraic-topology/fundamental-group
title: "Fundamental group"
summary: "Loops up to deformation as a group, computed for the circle with the winding number."
prerequisites: [topology/algebraic-topology/homotopy, topology/general-topology/connectedness, abstract-algebra/groups/quotient-groups-and-homomorphisms]
tags: [algebraic-topology, fundamental-group, winding-number]
aliases: [gruppo fondamentale, primo gruppo di omotopia, indice di avvolgimento]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapters Fundamental groups and Covering projections: product of paths, group structure, base point, circle and figure eight, lifting of paths."
---

Tie a rope around a pole and try to pull it in without lifting it over the top: it stays caught, and what matters is how many times it goes around. The fundamental group turns this into algebra. Its elements are closed paths from a chosen point, two paths counting as the same if one deforms into the other, and the product is "walk the first, then the second". For the circle the outcome is the group of integers, and the integer is the winding number.

## Loops and their product

Let $X$ be a topological space and $x_0\in X$ a base point. A **loop** at $x_0$ is a continuous $\gamma:[0,1]\to X$ with $\gamma(0)=\gamma(1)=x_0$. Two loops are identified when there is a [homotopy](homotopy.md) between them that keeps the end points fixed, that is a continuous $F:[0,1]^2\to X$ with
$$
F(s,0)=F(s,1)=x_0,\qquad F(0,t)=\alpha(t),\quad F(1,t)=\beta(t).
$$
We write $\alpha\simeq\beta$ and $[\alpha]$ for the class. The product walks each loop at double speed:
$$
(\alpha*\beta)(t)=\begin{cases}\alpha(2t)&0\le t\le\frac12,\\ \beta(2t-1)&\frac12\le t\le1.\end{cases}
$$
The **fundamental group** $\pi_1(X,x_0)$ is the set of classes with $[\alpha][\beta]=[\alpha*\beta]$.

**Theorem.** This product is well defined and makes $\pi_1(X,x_0)$ a group.

*Proof.* If $F$ deforms $\alpha$ to $\alpha'$ and $G$ deforms $\beta$ to $\beta'$, then for each $s$ the loop $F(s,\cdot)*G(s,\cdot)$ is defined, and these loops deform $\alpha*\beta$ to $\alpha'*\beta'$. So the product depends on the classes alone.

*Change of speed.* If $\varphi:[0,1]\to[0,1]$ is continuous with $\varphi(0)=0$ and $\varphi(1)=1$, then $\gamma\circ\varphi\simeq\gamma$ through $F(s,t)=\gamma\big((1-s)\varphi(t)+st\big)$. The argument stays in $[0,1]$ because this interval is convex, and it equals $0$ at $t=0$ and $1$ at $t=1$.

*Associativity.* The loop $(\alpha*\beta)*\gamma$ runs through the three pieces on the intervals ending at $\frac14,\frac12,1$, and $\alpha*(\beta*\gamma)$ on those ending at $\frac12,\frac34,1$. They differ by the piecewise linear $\varphi$ with $\varphi(\frac14)=\frac12$, $\varphi(\frac12)=\frac34$, so they are homotopic.

*Identity.* Let $e$ be the constant loop. Then $\gamma*e=\gamma\circ\varphi$ with $\varphi(t)=\min(2t,1)$, and $e*\gamma=\gamma\circ\varphi$ with $\varphi(t)=\max(2t-1,0)$.

*Inverse.* Put $\bar\gamma(t)=\gamma(1-t)$. Let $F(s,t)=\gamma\big((1-s)\,2t\big)$ for $t\le\frac12$ and $F(s,t)=\gamma\big((1-s)(2-2t)\big)$ for $t\ge\frac12$. At time $s$ one walks along $\gamma$ up to the parameter $1-s$ and returns. For $s=0$ this is $\gamma*\bar\gamma$, for $s=1$ it is $e$. Exchanging the roles of $\gamma$ and $\bar\gamma$ gives $\bar\gamma*\gamma\simeq e$. $\blacksquare$

## Base points and maps

If $\delta$ is a path from $x_0$ to $x_1$, the map $[\gamma]\mapsto[\bar\delta*\gamma*\delta]$ is an isomorphism $\pi_1(X,x_0)\to\pi_1(X,x_1)$: it respects products because $\delta*\bar\delta$ is homotopic to a constant, and its inverse uses $\bar\delta$ in place of $\delta$. Hence in a [path-connected](../general-topology/connectedness.md) space the group does not depend, up to isomorphism, on the base point. A path-connected space with trivial $\pi_1$ is called **simply connected**. A convex subset of $\mathbb R^n$ is an example, since straight lines contract each loop to $x_0$ with fixed ends.

A continuous $f:X\to Y$ gives a [homomorphism](../../abstract-algebra/groups/quotient-groups-and-homomorphisms.md) $f_*:\pi_1(X,x_0)\to\pi_1(Y,f(x_0))$, $f_*[\gamma]=[f\circ\gamma]$, because $f\circ(\alpha*\beta)=(f\circ\alpha)*(f\circ\beta)$. Clearly $(g\circ f)_*=g_*f_*$ and $\mathrm{id}_*=\mathrm{id}$, so homeomorphic spaces have isomorphic groups.

## The circle

Let $S^1=\{z\in\mathbb C:|z|=1\}$, base point $1$, and $p:\mathbb R\to S^1$, $p(x)=e^{2\pi\mathrm ix}$. Note that $p(x)=1$ exactly when $x\in\mathbb Z$.

**Lifting lemma.** Let $Q=[0,1]$ or $Q=[0,1]^2$, let $F:Q\to S^1$ be continuous and $F(0)=1$. There is exactly one continuous $\tilde F:Q\to\mathbb R$ with $p\circ\tilde F=F$ and $\tilde F(0)=0$.

*Proof.* $Q$ is compact, so $F$ is uniformly continuous, and there is an integer $N$ with $|F(\frac kNu)-F(\frac{k-1}Nu)|<2$ for all $u\in Q$ and $1\le k\le N$. The quotients $q_k(u)=F(\frac kNu)/F(\frac{k-1}Nu)$ then satisfy $|q_k(u)-1|<2$, so $q_k(u)\neq-1$. On $S^1\setminus\{-1\}$ the principal argument $\operatorname{Arg}\in(-\pi,\pi)$ is continuous. Define
$$
\tilde F(u)=\frac1{2\pi}\sum_{k=1}^N\operatorname{Arg}q_k(u).
$$
It is continuous, vanishes at $u=0$, and $p(\tilde F(u))=\prod_kq_k(u)=F(u)/F(0)=F(u)$. If $\tilde F'$ is another lift, $\tilde F-\tilde F'$ is continuous with integer values on the connected set $Q$, hence constant, and it is $0$ at $u=0$. $\blacksquare$

For a loop $\gamma$ at $1$ the **winding number** is $\deg\gamma=\tilde\gamma(1)$, an integer because $p(\tilde\gamma(1))=1$.

![Left: a loop on the circle, drawn with a growing radius so that its two turns can be seen. Right: its lift (red) ends at 2, and so does the lift of a homotopic loop (blue).](../../../figures/topology/algebraic-topology/lift-of-a-loop.svg)

**Theorem.** $\deg:\pi_1(S^1,1)\to\mathbb Z$ is a well-defined isomorphism.

*Proof.* *Well defined.* Let $F$ be a homotopy of loops from $\alpha$ to $\beta$ and $\tilde F$ its lift. The function $s\mapsto\tilde F(s,0)$ is continuous with integer values, so it is constantly $0$. By uniqueness $\tilde F(0,\cdot)=\tilde\alpha$ and $\tilde F(1,\cdot)=\tilde\beta$. The function $s\mapsto\tilde F(s,1)$ is also continuous and integer valued, hence constant: $\tilde\alpha(1)=\tilde\beta(1)$.

*Homomorphism.* If $\deg\alpha=m$, the lift of $\alpha*\beta$ is $\tilde\alpha$ followed by $m+\tilde\beta$, which ends at $m+\deg\beta$.

*Surjective.* The loop $t\mapsto e^{2\pi\mathrm int}$ has lift $nt$ and degree $n$.

*Injective.* If $\deg\gamma=0$, then $\tilde\gamma$ is a loop at $0$ in $\mathbb R$, and $F(s,t)=p\big((1-s)\tilde\gamma(t)\big)$ contracts $\gamma$ to the constant loop with fixed ends. $\blacksquare$

**The punctured plane.** The inclusion $i:S^1\to\mathbb C\setminus\{0\}$ and $r(z)=z/|z|$ satisfy $r\circ i=\mathrm{id}$. The straight line from $z$ to $z/|z|$ avoids the origin and does not move the point $1$, so for a loop $\gamma$ at $1$ it deforms $\gamma$ into $i\circ r\circ\gamma$ with fixed ends. Hence $i_*$ is an isomorphism and $\pi_1(\mathbb C\setminus\{0\},1)\cong\mathbb Z$. For a closed path that starts elsewhere, one lifts $\gamma/|\gamma|$ from any point above its start and takes the final value minus the initial one. This integer is also constant along a homotopy of closed paths whose starting point moves, because it varies continuously with $s$.

## Worked example: counting turns from samples

The formula in the lemma is an algorithm. Take $\gamma(t)=e^{4\pi\mathrm it}$, which goes twice around. With $N=5$ samples each quotient has argument $\frac{4\pi}5$, that is $144^\circ$, and the sum is $720^\circ$: winding number $2$, as it should be. With $N=3$ each true step is $240^\circ$, but the principal argument reads $-120^\circ$, and the sum gives $-1$, which is wrong. The condition of the lemma has been dropped: here $\frac{4\pi}{3}>\pi$, so some intermediate pair of points is antipodal for $u<1$. A loop must be sampled finely enough that no step reaches half a turn.

A consequence with no numbers at all: there is no continuous $r:D^2\to S^1$ that fixes the points of the boundary circle. If $i:S^1\to D^2$ is the inclusion, $r\circ i=\mathrm{id}$ would give $r_*i_*=\mathrm{id}_{\mathbb Z}$. But $i_*$ lands in $\pi_1(D^2)=0$, so $r_*i_*=0$, a contradiction.

## Common mistakes and where it leads

- *Free versus fixed ends.* Homotopies here fix the base point. Letting it move identifies conjugate elements, which is a coarser relation.
- *Assuming commutativity.* The circle gives an abelian group, but for the figure eight $\pi_1$ is the [free group](../../abstract-algebra/groups/free-groups-and-presentations.md) on two letters, where $ab\ne ba$ (not proved here).
- *Reading "trivial" as "no holes".* The sphere $S^2$ is simply connected but not contractible; its cavity is seen by [homology](homology.md).

The lifting argument is the model for *covering spaces*, and the *Seifert-van Kampen theorem* computes the group of a union.

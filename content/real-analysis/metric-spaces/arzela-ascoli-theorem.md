---
id: real-analysis/metric-spaces/arzela-ascoli-theorem
title: "Arzelà-Ascoli theorem"
summary: "Families of functions that are bounded and equally continuous have uniformly convergent subsequences."
prerequisites: [real-analysis/metric-spaces/uniform-convergence, real-analysis/metric-spaces/compact-metric-spaces]
tags: [compactness, equicontinuity, sequences-of-functions]
aliases: [Teorema di Ascoli-Arzelà, Equicontinuità]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-approximate.tex, section Equicontinuity and the Arzelà-Ascoli theorem: definitions, theorem and proof, bounded-derivative corollary, Peano exercise"
---

Every bounded sequence of real numbers has a convergent subsequence. For functions this is no longer true: the waves $\sin x,\sin2x,\sin3x,\dots$ stay between $-1$ and $1$, but they oscillate faster and faster and no subsequence settles on a continuous curve. The Arzelà-Ascoli theorem says that this is the kind of behaviour that has to be excluded. If the functions are bounded and one common limit holds for how abruptly they may change, a uniformly convergent subsequence exists. This makes it possible to construct a function as a limit of approximations, even when no formula for the limit is available.

## Equicontinuity

Let $(X,d)$ be a [compact metric space](./compact-metric-spaces.md), for example a closed bounded interval, and let $\mathcal F$ be a set of functions $X\to\mathbb R$.

- $\mathcal F$ is **pointwise bounded** if for every $x\in X$ there is a number $K_x$ with $|f(x)|\le K_x$ for all $f\in\mathcal F$.
- $\mathcal F$ is **uniformly equicontinuous** if for every $\varepsilon>0$ there is $\delta>0$ such that

$$
d(x,y)<\delta\quad\Longrightarrow\quad|f(x)-f(y)|<\varepsilon\qquad\text{for all }x,y\in X\text{ and all }f\in\mathcal F .
$$

Each continuous function on a compact space has its own $\delta$ for a given $\varepsilon$. Equicontinuity asks for one $\delta$ that serves the whole family.

The usual way to verify it is a common Lipschitz constant. If the functions are differentiable on $[a,b]$ and $|f'|\le M$ for all of them, with $M>0$, the [mean value theorem](../../calculus/derivatives/mean-value-theorem.md) gives $|f(x)-f(y)|\le M|x-y|$, and $\delta=\varepsilon/M$ works for the family.

## Statement and proof

**Theorem.** Let $X$ be a compact metric space and let $f_1,f_2,\dots:X\to\mathbb R$ be a pointwise bounded and uniformly equicontinuous sequence. Then it has a subsequence that converges [uniformly](./uniform-convergence.md) on $X$ to a continuous function.

*Proof.* The argument has three steps.

**Step 1: a countable dense set.** For each $m=1,2,\dots$ the balls of radius $1/m$ cover $X$, and by compactness finitely many of them suffice. Collect their centres for all $m$: the resulting set $D$ is countable, and every point of $X$ is within $1/m$ of a point of $D$, for each $m$. So $D$ is dense. If $D$ is finite, the next step stops after finitely many extractions, and the last subsequence serves.

**Step 2: a subsequence converging on $D$.** Write $D=\{p_1,p_2,\dots\}$. The numbers $f_n(p_1)$ are bounded, so by the Bolzano-Weierstrass theorem there is a subsequence $f_{1,1},f_{1,2},\dots$ of $(f_n)$ whose values at $p_1$ converge. The values of this subsequence at $p_2$ are bounded, so it has a further subsequence $f_{2,1},f_{2,2},\dots$ whose values converge at $p_2$, and still at $p_1$. Continue in this way. The $k$-th subsequence converges at $p_1,\dots,p_k$. Now take the diagonal

$$
g_n=f_{n,n}.
$$

This is a subsequence of the original sequence. From the index $k$ on, its terms belong, in order, to the $k$-th subsequence, so $g_n(p_k)$ converges. This holds for every $k$: $(g_n)$ converges at each point of $D$.

**Step 3: from $D$ to all of $X$, uniformly.** Let $\varepsilon>0$ and choose $\delta$ from equicontinuity for $\varepsilon/3$. Take $m$ with $1/m<\delta$. By Step 1 there are finitely many points $q_1,\dots,q_r$ of $D$ such that each $x\in X$ is within distance $\delta$ of one of them. Because they are finitely many, and $(g_n)$ converges at each, there is a single $N$ with

$$
|g_n(q_j)-g_k(q_j)|<\frac\varepsilon3\qquad\text{for all }n,k\ge N,\ j=1,\dots,r .
$$

Given $x\in X$, pick $q_j$ with $d(x,q_j)<\delta$. Then for $n,k\ge N$

$$
|g_n(x)-g_k(x)|\le|g_n(x)-g_n(q_j)|+|g_n(q_j)-g_k(q_j)|+|g_k(q_j)-g_k(x)|<\varepsilon .
$$

Here $N$ does not depend on $x$. So at each $x$ the numbers $g_n(x)$ form a Cauchy sequence and have a limit $g(x)$. Letting $k\to\infty$ gives $|g_n(x)-g(x)|\le\varepsilon$ for all $x\in X$ and $n\ge N$: the convergence is uniform. The functions $g_n$ are continuous, by equicontinuity, and a uniform limit of continuous functions is continuous. $\blacksquare$

## A worked example with numbers

On $[0,2\pi]$ let $f_n(x)=\sin(x+n)$. All values lie in $[-1,1]$ and $|f_n'|\le1$, so the theorem applies, with $\delta=\varepsilon$. The full sequence does not converge: consecutive functions satisfy

$$
\max_x|\sin(x+n+1)-\sin(x+n)|=2\sin\tfrac12\approx0.959 ,
$$

because $\sin A-\sin B=2\sin\frac{A-B}2\cos\frac{A+B}2$ and the cosine factor reaches $\pm1$ somewhere on a full period.

Here a convergent subsequence can be exhibited. The same identity gives

$$
\max_x|f_n(x)-\sin x|=2\left|\sin\tfrac n2\right| ,
$$

which is small when $n$ is close to a multiple of $2\pi$. For $n=6$ it is $0.282$; for $n=44$, since $44-14\pi\approx0.0177$, it is $0.0177$; for $n=710$, since $710-226\pi\approx0.00006$, it is $0.00006$. Indices with ever smaller error exist, and along them $f_n\to\sin x$ uniformly.

![Left: $\sin(nx)$ for $n=1,4,16$, bounded but not equicontinuous, since the curves become steeper without limit. Right: $\sin(x+n)$, with slopes at most 1; for $n=44$ the curve is indistinguishable by eye from $\sin x$, the dashed line.](../../../figures/real-analysis/metric-spaces/equicontinuous-family.svg)

## Each hypothesis is needed

- **Equicontinuity.** Take $f_n(x)=\sin(nx)$ on $[0,2\pi]$. Suppose a subsequence converged uniformly to $g$. Then $g$ would be continuous with $g(0)=0$. But $f_n\!\left(\frac\pi{2n}\right)=1$, so uniform convergence would force $g\!\left(\frac\pi{2n}\right)\to1$ along the subsequence, while continuity forces it to tend to $g(0)=0$. This is a contradiction.
- **Boundedness.** The constants $f_n=n$ are equicontinuous (any $\delta$ works), and no subsequence converges.
- **Compactness of $X$.** On $\mathbb R$, let $f_n(x)=\max\{0,1-|x-n|\}$, a bump of height $1$ centred at $n$. The family is bounded and has Lipschitz constant $1$. It tends to $0$ at each point, but the largest value is always $1$, so no subsequence converges uniformly.

There is also a converse. If $\mathcal F$ is a set of continuous functions on a compact $X$ in which every sequence has a uniformly convergent subsequence, then $\mathcal F$ is bounded and uniformly equicontinuous. For equicontinuity, suppose it failed for some $\varepsilon$. For each $n$ there would be $f_n\in\mathcal F$ and points $x_n,y_n$ with $d(x_n,y_n)<1/n$ and $|f_n(x_n)-f_n(y_n)|\ge\varepsilon$. Pass to a subsequence with $f_n\to g$ uniformly. Since $g$ is uniformly continuous, $|g(x_n)-g(y_n)|\to0$, and therefore $|f_n(x_n)-f_n(y_n)|\to0$: a contradiction. Boundedness is similar: functions $f_n$ with $\max|f_n|\ge n$ cannot have a uniformly convergent subsequence.

In the space $C(X)$ of continuous functions with the maximum distance, the two halves together say that a set is compact if and only if it is closed, bounded and uniformly equicontinuous.

## Common mistakes and where it leads

- **Expecting the whole sequence to converge.** The theorem gives a subsequence, and different subsequences may have different limits. In the example above, other choices of indices lead to $\sin(x+c)$ for other constants $c$.
- **Checking continuity of each function instead of equicontinuity.** Every $\sin(nx)$ is Lipschitz, but with constant $n$.
- **Thinking that closed and bounded is enough.** That is true in $\mathbb R^k$; in $C([0,1])$ the closed unit ball is not compact.

A classical application is *Peano's existence theorem* for $y'=F(x,y)$ with $F$ merely continuous. Euler's polygonal approximations have slopes bounded by a common constant, so a subsequence converges uniformly, and the limit is shown to be a solution. Compared with the [Picard-Lindelöf theorem](./picard-lindelof-theorem.md) one gives up the Lipschitz condition, and loses uniqueness. The same idea shows that integral operators with a continuous kernel, such as those in [Fredholm equations](../../analysis/integral-equations/fredholm-equations.md), send bounded sets of functions to sets with compact closure.

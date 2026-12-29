---
id: functional-analysis/operators/semigroups-of-operators
title: "Semigroups of operators"
summary: "Exponentials of unbounded operators that solve evolution equations such as heat flow, and the Hille-Yosida theorem."
prerequisites: [functional-analysis/banach-spaces/uniform-boundedness-principle, analysis/distributions-and-function-spaces/bounded-and-unbounded-operators]
tags: [functional-analysis, evolution-equations, heat-equation]
aliases: [Semigruppi di operatori, Teorema di Hille-Yosida, Generatore infinitesimale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: 'Background only, determinants chapter, problem "Exponential matrix": the exponential series of a matrix. Semigroups and Hille-Yosida are not covered.'
  - title: "Energy preserving evolutions over Bosonic systems"
    author: "P. Gondolf, T. Möbus, C. Rouzé"
    url: "https://arxiv.org/abs/2307.13801"
    license: "CC-BY-4.0"
    note: 'Section 2.3: semigroup axioms, closed and densely defined generator, solution of the Cauchy problem, and Theorem 2.5 (Hille-Yosida); the page is the case omega = 0.'
  - title: "Transport-Reaction Systems: Higher-Dimensional Domains and a Qualitative Dichotomy"
    author: "B. Geiger"
    url: "https://arxiv.org/abs/2210.00416"
    license: "CC-BY-4.0"
    note: 'Appendix B: Definitions B.1 and B.3 (semigroup, generator), Theorem B.4 (growth bound), Theorem B.6 (general Hille-Yosida). Its generator is written -A.'
---

The equation $u'=au$ for a number $a$ has the solution $u(t)=e^{ta}u(0)$. Many evolution laws look the same, with $u(t)$ a whole function of space and $a$ replaced by an operator: for heat flow it is the second derivative. That operator is unbounded, and the exponential series breaks down for many initial data. Semigroup theory turns the question around. It starts from the flow, a family of operators that advance the state by a time $t$, and asks which operators can drive such a flow. The Hille-Yosida theorem answers in terms of resolvents, which are bounded.

## Definition and the bounded case

Let $X$ be a Banach space. A **strongly continuous semigroup** is a family of bounded operators $T(t)$ on $X$, $t\ge0$, with

1. $T(0)=I$;
2. $T(t+s)=T(t)T(s)$ for all $t,s\ge0$;
3. $T(t)x\to x$ in norm as $t\to0^+$, for every $x\in X$.

If $A$ is a bounded operator, the series $e^{tA}=\sum_n t^nA^n/n!$ converges in norm, since its terms are bounded by $t^n\|A\|^n/n!$. It satisfies the three conditions, and $\frac{\dd}{\dd t}e^{tA}=Ae^{tA}$. In this case the convergence $e^{tA}\to I$ holds even in the operator norm. Condition 3 asks for less, and the difference is essential.

**Growth bound.** There are $M\ge1$ and $\omega\ge 0$ with $\|T(t)\|\le Me^{\omega t}$ for all $t\ge0$.

*Proof.* First, $\|T(t)\|$ is bounded on some interval $[0,\delta]$. Otherwise there would be $t_n\to0$ with $\|T(t_n)\|\to\infty$; but $T(t_n)x\to x$ is bounded for each $x$, contradicting the [uniform boundedness principle](../banach-spaces/uniform-boundedness-principle.md). Let $M\geq 1$ be a bound on $[0,\delta]$, and write $t=n\delta+s$ with $0\le s<\delta$. Then $\|T(t)\|\le M\cdot M^n\le Me^{\omega t}$ with $\omega=(\ln M)/\delta$. $\blacksquare$

It follows that $t\mapsto T(t)x$ is continuous on $[0,\infty)$. A semigroup with $\|T(t)\|\le1$ is a **contraction semigroup**.

The three conditions have a direct reading. The first says that waiting no time changes nothing. The second says that the state at one instant determines the future: advancing by $s$ and then by $t$ is the same as advancing by $t+s$, with no memory of how the state was reached. The third excludes jumps at the start. Notice that time runs forward: nothing guarantees that $T(t)$ has an inverse, and for heat flow it has no bounded one.

## The generator

The **generator** $A$ of the semigroup is its derivative at zero:
$$
Ax=\lim_{h\to0^+}\frac{T(h)x-x}{h},
$$
with domain $D(A)$ the set of $x$ for which the limit exists. In general $A$ is an [unbounded operator](../../analysis/distributions-and-function-spaces/bounded-and-unbounded-operators.md).

**Theorem.** $D(A)$ is dense, and for $x\in D(A)$ the function $u(t)=T(t)x$ stays in $D(A)$ and solves $u'=Au$, $u(0)=x$.

*Proof.* For $x\in X$ let $x_t=\frac1t\int_0^tT(s)x\,\dd s$. By continuity $x_t\to x$ as $t\to0$. Moreover
$$
\frac{T(h)-I}{h}\int_0^tT(s)x\,\dd s=\frac1h\int_t^{t+h}T(s)x\,\dd s-\frac1h\int_0^hT(s)x\,\dd s\;\longrightarrow\;T(t)x-x ,
$$
so $x_t\in D(A)$, and the domain is dense. If $x\in D(A)$, then
$$
\frac{T(h)-I}{h}T(t)x=T(t)\frac{T(h)x-x}{h}\longrightarrow T(t)Ax ,
$$
so $T(t)x\in D(A)$, $AT(t)x=T(t)Ax$, and the right derivative of $u$ is $T(t)Ax$. For the left derivative,
$$
\frac{T(t)x-T(t-h)x}{h}=T(t-h)\frac{T(h)x-x}{h}\longrightarrow T(t)Ax
$$
by the bound on $\|T\|$ and strong continuity. $\blacksquare$

Integrating gives $T(t)x-x=\int_0^tT(s)Ax\,\dd s$. If $x_n\to x$ and $Ax_n\to y$, passing to the limit yields $T(t)x-x=\int_0^tT(s)y\,\dd s$; dividing by $t$ shows $x\in D(A)$ and $Ax=y$. So the generator is a *closed* operator.

## Worked example: heat on an interval

On $X=L^2(0,\pi)$ consider $u_t=u_{xx}$ with $u=0$ at both ends. Expanding in sines, $f=\sum_nb_n\sin nx$, define
$$
T(t)f=\sum_{n\ge1}e^{-n^2t}\,b_n\sin nx .
$$
The semigroup law is $e^{-n^2t}e^{-n^2s}=e^{-n^2(t+s)}$, and $\|T(t)\|=e^{-t}\le1$. Strong continuity follows by splitting the sum: the tail is small uniformly in $t$, and the finitely many remaining factors tend to $1$. The generator multiplies $b_n$ by $-n^2$, that is, $Af=f''$, with domain given by $\sum n^4|b_n|^2<\infty$.

For $f=\sin x+\tfrac12\sin3x$ and $t=0.1$ the coefficients become $e^{-0.1}\approx0.905$ and $\tfrac12e^{-0.9}\approx0.203$. At $x=\pi/2$ the value goes from $1-0.5=0.5$ up to about $0.905-0.203=0.702$: the dip in the middle fills with heat from the two bumps at its sides, while the total decays.

![Heat flow from $\sin x+\frac12\sin 3x$ at times $0$, $0.1$, $0.3$ and $1$: the third harmonic disappears first, then the remaining bump decays.](../../../figures/functional-analysis/operators/heat-semigroup-profiles.svg)

Here $\|T(t)-I\|=\sup_n(1-e^{-n^2t})=1$ for every $t>0$, so the convergence to the identity is strong but not in norm. Moreover the exponential series fails: for $b_n=1/n^3$ the function $f$ lies in $D(A)$ and $Af$ has coefficients $-1/n$, but $A^2f$ would have coefficients $n$, which are not square summable.

## The Hille-Yosida theorem

**Theorem.** A linear operator $A$ with domain $D(A)\subset X$ generates a contraction semigroup if and only if $A$ is closed, $D(A)$ is dense, and for every real $\lambda>0$ the operator $\lambda-A:D(A)\to X$ is bijective with $\|(\lambda-A)^{-1}\|\le1/\lambda$.

*Necessity.* Closedness and density were shown above. For $\lambda>0$ put $R_\lambda x=\int_0^\infty e^{-\lambda s}T(s)x\,\dd s$, the Laplace transform of the flow. Then $\|R_\lambda x\|\le\int_0^\infty e^{-\lambda s}\|x\|\,\dd s=\|x\|/\lambda$. A change of variable gives
$$
\frac{T(h)-I}{h}R_\lambda x=\frac{e^{\lambda h}-1}{h}R_\lambda x-\frac{e^{\lambda h}}{h}\int_0^he^{-\lambda s}T(s)x\,\dd s\longrightarrow\lambda R_\lambda x-x ,
$$
so $R_\lambda x\in D(A)$ and $(\lambda-A)R_\lambda x=x$. For $x\in D(A)$ we have $R_\lambda Ax=AR_\lambda x$, because $A$ is closed and commutes with $T(s)$; hence $R_\lambda(\lambda-A)x=x$ too.

*Sufficiency, key step.* Write $R_\lambda=(\lambda-A)^{-1}$ and approximate $A$ by the bounded operators $A_\lambda=\lambda AR_\lambda=\lambda^2R_\lambda-\lambda$. For $x\in D(A)$, $\|\lambda R_\lambda x-x\|=\|R_\lambda Ax\|\le\|Ax\|/\lambda\to0$. Since $\|\lambda R_\lambda\|\le1$ and $D(A)$ is dense, $\lambda R_\lambda y\to y$ for all $y$, so $A_\lambda x=\lambda R_\lambda Ax\to Ax$ as $\lambda\to\infty$. The exponentials are contractions:
$$
\|e^{tA_\lambda}\|\le e^{-\lambda t}e^{\lambda^2t\|R_\lambda\|}\le1 .
$$
The operators $A_\lambda$, $A_\mu$ commute, so writing the difference as the integral of a derivative,
$$
\|e^{tA_\lambda}x-e^{tA_\mu}x\|=\Big\|\int_0^t e^{(t-s)A_\mu}e^{sA_\lambda}(A_\lambda-A_\mu)x\,\dd s\Big\|\le t\,\|A_\lambda x-A_\mu x\| .
$$
Hence $e^{tA_\lambda}x$ converges, uniformly for bounded $t$, first on $D(A)$ and then on $X$ by density. The limits form a contraction semigroup. We leave out the final verification that its generator is exactly $A$, so this direction is not fully proved here.

In the heat example $(\lambda-A)^{-1}$ multiplies $b_n$ by $1/(\lambda+n^2)$, so its norm is $1/(\lambda+1)<1/\lambda$, as the theorem requires. The backward operator $-A$ fails: $\lambda+A$ is not injective at $\lambda=1$, since it kills $\sin x$.

The practical value of the theorem is that it replaces a question about an evolution in time with a stationary one. To show that a flow exists, one checks that the domain is dense and that, for each $\lambda>0$ and each right-hand side $g$, the equation $\lambda u-Au=g$ has exactly one solution, with $\|u\|\le\|g\|/\lambda$. (The operator is then closed, because its resolvent is bounded.) For a differential operator this is a boundary value problem, with no time in it.

## Common mistakes

- Omitting the domain. The boundary conditions of the heat problem live in $D(A)$; the same formula $f''$ with zero derivative at both ends generates another semigroup, which leaves constants unchanged.
- Expecting smoothing from every semigroup. Translation $T(t)f(x)=f(x+t)$ on $L^2(\mathbb{R})$ is strongly continuous and leaves jumps as sharp as they were.
- Running time backward. A semigroup is defined for $t\ge0$; the factors $e^{n^2t}$ of reversed heat flow are unbounded.

## Where it leads

The model case is the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md). When the generator has the form $iH$ with $H$ self-adjoint, the flow extends to all real times and is unitary: this is *Stone's theorem*, the frame of quantum dynamics. For equations with variable coefficients, the resolvent bound is typically verified through [weak solutions](weak-solutions-of-pdes.md) in [Sobolev spaces](sobolev-spaces.md).

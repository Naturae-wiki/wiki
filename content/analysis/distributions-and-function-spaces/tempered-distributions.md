---
id: analysis/distributions-and-function-spaces/tempered-distributions
title: Tempered distributions
summary: Continuous linear functionals on rapidly decaying functions, for which the Fourier transform is always defined.
prerequisites: [analysis/distributions-and-function-spaces/dirac-delta]
tags: [distributions, schwartz-space, fourier]
aliases: [distribuzioni temperate]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Tempered distributions are the natural extension of the [Dirac delta](dirac-delta.md): they let one differentiate non-differentiable functions and Fourier transform objects such as constants, plane waves and polynomials, which are not integrable. A distribution is not evaluated at points; it is evaluated against a smooth, rapidly decaying "test function".

## Schwartz space and its dual

The Schwartz space $\mathcal S(\mathbb R)$ consists of infinitely differentiable functions $\varphi$ such that $x^m\varphi^{(n)}(x)$ is bounded for all integers $m,n\ge0$: the function and all its derivatives decay faster than any inverse power. The Gaussian $e^{-x^2}$ belongs to $\mathcal S$; $e^{-|x|}$ does not (it has a kink) and $1/(1+x^2)$ does not (it decays only as a power). A tempered distribution $T$ is a linear functional $\varphi\mapsto\langle T,\varphi\rangle$ on $\mathcal S$ that is continuous: if $\varphi_j\to0$ in the sense that every quantity $\sup|x^m\varphi_j^{(n)}|\to0$, then $\langle T,\varphi_j\rangle\to0$. The set of all of them is the dual space $\mathcal S'(\mathbb R)$.

## Examples

Every locally integrable function $f$ growing at most like a polynomial defines a distribution, $\langle T_f,\varphi\rangle=\int f\varphi\,\dd x$. The delta, $\langle\delta_a,\varphi\rangle=\varphi(a)$, and all its derivatives are tempered, as are $1$, $x^n$, $e^{\mathrm{i}kx}$ and the Heaviside step $\Theta$. By contrast $e^{x}$ and $e^{x^2}$ grow too fast: they are not tempered, and have no Fourier transform in this sense. The discrete picture is a vector paired against a test vector; here the pairing is an integral against $\varphi$.

## Calculus on distributions

Operations are defined by moving them onto the test function, so as to agree with ordinary integration by parts:

$$
\langle T',\varphi\rangle=-\langle T,\varphi'\rangle,\qquad \langle \hat T,\varphi\rangle=\langle T,\hat\varphi\rangle,\qquad \langle xT,\varphi\rangle=\langle T,x\varphi\rangle .
$$

Here $\hat\varphi(k)=\int\varphi(x)e^{-\mathrm{i}kx}\dd x$. Since the [Fourier transform](../fourier-analysis-and-transforms/fourier-transform.md) maps $\mathcal S$ to itself continuously, $\hat T$ is always defined, and the usual rules (derivative becomes multiplication by $\mathrm{i}k$, shift becomes phase) continue to hold. In particular
$$
\widehat{\delta}=1,\qquad \widehat{1}=2\pi\,\delta(k),\qquad \widehat{e^{\mathrm{i}k_0x}}=2\pi\,\delta(k-k_0),\qquad \widehat{\delta'}=\mathrm{i}k .
$$

## Worked example

The step function has $\Theta'=\delta$: for any $\varphi\in\mathcal S$, $\langle\Theta',\varphi\rangle=-\int_0^\infty\varphi'\,\dd x=\varphi(0)$. Likewise $\langle\delta',\varphi\rangle=-\varphi'(0)$, and $\langle\delta'',\varphi\rangle=\varphi''(0)$. For $\varphi(x)=(1+x)e^{-x^2}$, expand $\varphi=e^{-x^2}+xe^{-x^2}$: the second derivative at $0$ of $e^{-x^2}$ is $-2$ and that of the odd function $xe^{-x^2}$ is $0$, so $\langle\delta'',\varphi\rangle=-2$, while $\langle\delta',\varphi\rangle=-\varphi'(0)=-1$. As a check on the transform rule, $\langle\hat\delta,\varphi\rangle=\langle\delta,\hat\varphi\rangle=\hat\varphi(0)=\int\varphi\,\dd x=\langle1,\varphi\rangle$, so $\hat\delta=1$.

## Use in physics

Tempered distributions justify the formal manipulations of quantum mechanics (plane waves $e^{\mathrm{i}kx}$ as momentum eigenfunctions, $\delta(x-x_0)$ as position eigenfunctions) and of Green's functions in field theory. They are the outer layer of a [rigged Hilbert space](rigged-hilbert-spaces.md), where $\mathcal S\subset L^2\subset\mathcal S'$.

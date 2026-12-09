---
id: analysis/fourier-analysis-and-transforms/convolution
title: Convolution
summary: An operation combining two functions that becomes a product under Fourier and Laplace transforms.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [convolution, fourier, response-functions]
aliases: [convoluzione]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Convolution combines two functions into a third by sliding one across the other and integrating the overlap. It describes how a linear, translation-invariant system turns an input into an output, and how independent random contributions add. Its great virtue is that the [Fourier transform](fourier-transform.md) turns it into an ordinary product.

## Definition

For functions $f$ and $g$ of a variable $x$, the convolution is

$$
(f*g)(x)=\int_{-\infty}^{\infty} f(y)\,g(x-y)\,\dd y .
$$

It is commutative, associative and distributive over addition: $f*g=g*f$, $(f*g)*h=f*(g*h)$. For functions that vanish for negative argument (causal functions of time) the limits reduce to $0$ and $t$, the form used with the [Laplace transform](laplace-transform.md). If $[f]$ and $[g]$ are the dimensions of the two functions, then $[f*g]=[f][g][L]$, the extra length coming from $\dd y$.

## Convolution theorem

With $\hat f(k)=\int f e^{-\mathrm{i}kx}\dd x$,

$$
\widehat{f*g}(k)=\hat f(k)\,\hat g(k),\qquad \widehat{fg}(k)=\frac{1}{2\pi}\,(\hat f*\hat g)(k).
$$

The first identity follows by writing $\int\!\!\int f(y)g(x-y)e^{-\mathrm{i}kx}\dd y\,\dd x$ and substituting $u=x-y$, which factorizes the double integral into $\int f(y)e^{-\mathrm{i}ky}\dd y\int g(u)e^{-\mathrm{i}ku}\dd u$. The same statement holds for the Laplace transform with causal functions. Consequently the convolution can be computed by multiplying transforms and inverting, which is also how fast numerical convolution is done.

## Worked examples

**Two boxes.** Let $f=g=1$ on $0\le x\le1$ and $0$ elsewhere. Then $(f*f)(x)=\int f(y)f(x-y)\dd y$ is the overlap length of the two boxes: $x$ for $0\le x\le1$, $2-x$ for $1\le x\le 2$, and $0$ otherwise. It is a triangle, with $(f*f)(0.5)=0.5$ and peak value $1$ at $x=1$. Its transform is the square of the box transform, as the theorem requires. Convolution smooths: the result is continuous although the inputs jump.

**Gaussians.** Take normalized Gaussians $G_\sigma(x)=\frac{1}{\sigma\sqrt{2\pi}}e^{-x^2/(2\sigma^2)}$. Their transforms are $e^{-\sigma^2k^2/2}$, so $\hat G_{\sigma_1}\hat G_{\sigma_2}=e^{-(\sigma_1^2+\sigma_2^2)k^2/2}$ and therefore $G_{\sigma_1}*G_{\sigma_2}=G_\sigma$ with $\sigma^2=\sigma_1^2+\sigma_2^2$. For $\sigma_1=3$ and $\sigma_2=4$ the width is $\sigma=\sqrt{9+16}=5$. This is the statement that the variances of independent random variables add, because the density of a sum of independent variables is the convolution of their densities.

## Use in physics

A linear system with response function (Green's function) $G(t)$ responds to a force $F(t)$ with $x(t)=\int G(t-t')F(t')\dd t'$, a convolution; in frequency space this is $\hat x(\omega)=\hat G(\omega)\hat F(\omega)$, so each frequency responds independently. A spectral line broadened by two independent mechanisms is the convolution of the two profiles, and a measurement with finite resolution gives the true signal convolved with the instrument function. In the limit where one function is a [Dirac delta](../distributions-and-function-spaces/dirac-delta.md), $f*\delta=f$: the delta is the identity of convolution and its transform is $1$.

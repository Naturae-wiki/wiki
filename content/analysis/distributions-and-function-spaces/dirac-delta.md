---
id: analysis/distributions-and-function-spaces/dirac-delta
title: Dirac delta
summary: A generalized function that picks out the value of a test function at a point.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [dirac-delta, generalized-functions, point-sources]
aliases: [delta di Dirac]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Dirac delta $\delta(x)$ models an idealized point source: a unit charge at a single point, a unit impulse delivered in zero time, a particle with exactly known position. No ordinary function has the required properties, so $\delta$ is defined by what it does inside an integral, as a distribution.

## Definition and sifting property

The defining property is that for every smooth test function $\varphi(x)$ and every real $a$,

$$
\int_{-\infty}^{\infty}\delta(x-a)\,\varphi(x)\,\dd x=\varphi(a).
$$

This is the sifting property. Setting $\varphi=1$ gives $\int\delta\,\dd x=1$. The delta is "zero away from the origin and infinite at it" only as a loose picture. Dimensionally, since $\delta(x)\,\dd x$ is dimensionless, $[\delta(x)]=1/[x]$. A rigorous reading is that $\delta$ is a linear functional $\varphi\mapsto\varphi(0)$, which is why it belongs to the class of [tempered distributions](tempered-distributions.md).

## Representations as limits

Any family of peaked functions with unit area that narrows to zero width converges to $\delta$ when integrated against a smooth $\varphi$. Examples are the Gaussian $\frac{1}{\epsilon\sqrt{\pi}}e^{-x^2/\epsilon^2}$ and the Lorentzian $\frac{1}{\pi}\frac{\epsilon}{x^2+\epsilon^2}$ as $\epsilon\to0$. A useful Fourier representation follows from the inverse [Fourier transform](../fourier-analysis-and-transforms/fourier-transform.md) of the constant function $1$:

$$
\delta(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{\mathrm{i}kx}\,\dd k,\qquad \hat\delta(k)=1.
$$

It expresses completeness of plane waves and is the source of the normalization $\langle k|k'\rangle=\delta(k-k')$ used for continuous spectra in quantum mechanics.

## Rules and derivatives

For real $a\neq0$ and a differentiable $g$ with simple zeros $x_i$ (so $g'(x_i)\ne0$):

$$
\delta(ax)=\frac{\delta(x)}{|a|},\qquad \delta\big(g(x)\big)=\sum_i\frac{\delta(x-x_i)}{|g'(x_i)|},\qquad f(x)\,\delta(x-a)=f(a)\,\delta(x-a).
$$

The derivative is defined by integrating by parts with the boundary terms discarded: $\int\delta'(x-a)\varphi(x)\,\dd x=-\varphi'(a)$. The Heaviside step function $\Theta$ satisfies $\Theta'=\delta$. Expressed in three dimensions, $\delta^3(\vec r)=\delta(x)\delta(y)\delta(z)$ and $\nabla^2\frac{1}{r}=-4\pi\delta^3(\vec r)$.

## Worked example

Evaluate $I=\int_{-\infty}^{\infty}\delta(x^2-4)\,(x+3)\,\dd x$. Here $g(x)=x^2-4$ has zeros at $x=\pm2$ with $|g'(\pm2)|=|2x|=4$. Thus

$$
I=\frac{(2+3)}{4}+\frac{(-2+3)}{4}=\frac54+\frac14=\frac32 .
$$

Another check: with $\varphi(x)=(1+x)e^{-x^2}$ one has $\varphi'(0)=1$, so $\int\delta'(x)\varphi(x)\dd x=-1$. In physics, a point charge $q$ at $\vec r_0$ has density $\rho=q\,\delta^3(\vec r-\vec r_0)$, whose integral over any region containing $\vec r_0$ is $q$. A force $F=J\,\delta(t-t_0)$ delivers an impulse $\int F\dd t=J$, with units of momentum if $J$ is. The response of a system to a delta source is its [Green's function](../../differential-equations/greens-functions/greens-functions-for-differential-operators.md).

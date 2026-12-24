---
id: analysis/distributions-and-function-spaces/dirac-delta
title: Dirac delta
summary: A generalized function that picks out the value of a test function at a point.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [dirac-delta, generalized-functions, point-sources]
aliases: [delta di Dirac]
references:
  - title: "Dirac delta function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dirac_delta_function"
    license: "CC-BY-SA-4.0"
    note: "Definition as a functional, limits of narrow functions, composition rule, derivatives, history (Schwartz)."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A bat strikes a ball. The contact lasts about a millisecond and the force during it varies in a complicated way, but the flight of the ball depends only on the total push. The **Dirac delta** $\delta(x)$ is the tool for such cases: it describes something concentrated at one point whose total amount is all that matters, like a point charge, an instantaneous kick, or a perfectly sharp spectral line. The picture to keep in mind is a spike of area one whose width has been shrunk to zero. No ordinary function has that property, so the delta is defined not by its values but by what it does inside an integral.

## Definition and the sifting property

The delta is defined by its action on smooth functions $\varphi(x)$, called test functions. For every real number $a$,

$$
\int_{-\infty}^{\infty}\delta(x-a)\,\varphi(x)\,\dd x=\varphi(a).
$$

This is the **sifting property**: out of all the values of $\varphi$, the delta picks the one at $a$. The integral sign is a notation for the rule $\varphi\mapsto\varphi(a)$, a linear map from functions to numbers. Such a map is called a *distribution*, and the theory made rigorous by Laurent Schwartz in the 1940s is the subject of the page on [tempered distributions](tempered-distributions.md).

Only the behaviour of $\varphi$ near $a$ matters, so the constant $\varphi=1$ is allowed too, and gives $\int\delta(x)\,\dd x=1$. Over an interval, the integral is $\varphi(a)$ if $a$ lies inside and zero if $a$ lies outside.

**Units.** Since $\delta(x)\,\dd x$ is a pure number, $\delta(x)$ has the units of $1/x$: $\mathrm{m^{-1}}$ for a position, $\mathrm{s^{-1}}$ for a time. This makes a useful check on any formula that contains a delta.

## The delta as a limit

Take a bell curve of unit area and squeeze it. The Gaussians

$$
\eta_\sigma(x)=\frac{1}{\sigma\sqrt{2\pi}}\,e^{-x^2/(2\sigma^2)}
$$

all have area $1$, whatever their standard deviation $\sigma$ (left panel of the figure). For small $\sigma$ only values of $\varphi$ close to the origin count, and there $\varphi(x)\approx\varphi(0)+x\,\varphi'(0)+\frac12x^2\varphi''(0)$. Integrating term by term, with $\int x\,\eta_\sigma\,\dd x=0$ and $\int x^2\eta_\sigma\,\dd x=\sigma^2$,

$$
\int_{-\infty}^\infty\eta_\sigma(x)\,\varphi(x)\,\dd x\approx\varphi(0)+\frac{\sigma^2}{2}\,\varphi''(0)\;\longrightarrow\;\varphi(0)\quad\text{as }\sigma\to0 .
$$

The error shrinks as the square of the width. For $\varphi=\cos x$ the integral is exactly $e^{-\sigma^2/2}$: it is $0.882$ for $\sigma=0.5$, $0.9950$ for $\sigma=0.1$ and $0.99995$ for $\sigma=0.01$, approaching $\cos0=1$.

The shape of the bell does not matter. The Lorentzian $\frac1\pi\frac{\epsilon}{x^2+\epsilon^2}$ tends to $\delta(x)$ too as $\epsilon\to0$, and so does a narrow box. Even an oscillating function will do: cutting off the integral of plane waves at $|k|=K$ gives

$$
\frac{1}{2\pi}\int_{-K}^{K}e^{\mathrm{i}kx}\,\dd k=\frac{\sin Kx}{\pi x}\;\longrightarrow\;\delta(x)\quad\text{as }K\to\infty .
$$

This is the usual formula $\delta(x)=\frac1{2\pi}\int e^{\mathrm{i}kx}\,\dd k$. It says that the [Fourier transform](../fourier-analysis-and-transforms/fourier-transform.md) of the delta is the constant $\hat\delta(k)=\int\delta(x)\,e^{-\mathrm{i}kx}\,\dd x=1$: a perfect spike contains all wavenumbers equally.

![Left: three Gaussians centred on zero, all of area 1, with standard deviation 0.5 (dotted), 0.2 (dashed) and 0.1 (solid); the narrower, the taller. Right: a narrow bell $\eta(x)$ of area 1 and $\eta(2x)$, which has the same height and half the width, so its area is 1/2; this is why $\delta(2x)$ equals half of $\delta(x)$.](../../../figures/analysis/distributions-and-function-spaces/dirac-delta-narrowing-and-scaling.svg)

## Changing the argument

**Scaling.** For a real constant $a\neq0$, substitute $u=ax$ in $\int\delta(ax)\,\varphi(x)\,\dd x$. For $a>0$, $\dd x=\dd u/a$ and the result is $\varphi(0)/a$. For $a<0$ the limits also swap, which supplies another minus sign. In both cases

$$
\delta(ax)=\frac{\delta(x)}{|a|} .
$$

The right panel of the figure shows why: compressing a spike sideways without changing its height reduces its area. With $a=-1$ the rule says that the delta is even.

**A function in the argument.** Let $g(x)$ be continuously differentiable with simple zeros $x_i$, meaning $g(x_i)=0$ and $g'(x_i)\neq0$. The spike $\delta(g(x))$ is active only near each zero, where $g(x)\approx g'(x_i)(x-x_i)$. Applying the scaling rule at each,

$$
\delta\big(g(x)\big)=\sum_i\frac{\delta(x-x_i)}{|g'(x_i)|} .
$$

**Worked example.** Evaluate $I=\int_{-\infty}^\infty\delta(x^2-4)\,(x+3)\,\dd x$. The zeros of $x^2-4$ are $x=\pm2$, and there $|g'|=|2x|=4$. So

$$
I=\frac{2+3}{4}+\frac{-2+3}{4}=\frac54+\frac14=\frac32 .
$$

Replacing the delta by a Gaussian with $\sigma=0.001$ and integrating numerically gives $1.5000$. Forgetting the factor $1/|g'|$ would have given $6$.

## Derivatives and the step function

The derivative of a delta is defined by integrating by parts as if it were an ordinary function that vanishes at infinity:

$$
\int_{-\infty}^\infty\delta'(x-a)\,\varphi(x)\,\dd x=-\int_{-\infty}^\infty\delta(x-a)\,\varphi'(x)\,\dd x=-\varphi'(a).
$$

For example, $\varphi=(1+x)e^{-x^2}$ has $\varphi'(0)=1$, so $\int\delta'(x)\,\varphi(x)\,\dd x=-1$. Physically, $\delta'$ is the limit of two opposite spikes brought together: a point dipole.

The same rule lets us differentiate a jump. Let $\Theta(x)$ be the step function, $0$ for $x<0$ and $1$ for $x>0$. For a test function that vanishes at infinity,

$$
\int_{-\infty}^\infty\Theta'(x)\,\varphi(x)\,\dd x=-\int_0^\infty\varphi'(x)\,\dd x=\varphi(0),
$$

so $\Theta'(x)=\delta(x)$. Wherever a function jumps, its derivative contains a delta multiplied by the size of the jump.

## Kicks and point sources

**An impulse.** A force $F(t)=J\,\delta(t-t_0)$ delivers a total [impulse](../../mechanics/newtonian-dynamics/impulse.md) $\int F\,\dd t=J$ at the instant $t_0$. The units agree: $J$ in $\mathrm{N\,s}$ times $\mathrm{s^{-1}}$ gives newtons. For a mass $m$, integrating $m\dot v=J\,\delta(t-t_0)$ across $t_0$ gives a jump $\Delta v=J/m$. A ball of $0.145\unit{kg}$ struck with $J=5.8\unit{N\,s}$ changes its velocity by $40\unit{m/s}$. If the real contact lasts $1\unit{ms}$, the average force is $5800\unit{N}$, but its detailed shape is irrelevant to the flight that follows. The delta is a good model because the contact is short compared with everything else in the problem.

**A point charge.** In three dimensions $\delta^3(\vec r)=\delta(x)\,\delta(y)\,\delta(z)$, with units $\mathrm{m^{-3}}$. A charge $q$ at $\vec r_0$ has density $\rho=q\,\delta^3(\vec r-\vec r_0)$. Its potential is proportional to $1/r$, and the matching identity is

$$
\nabla^2\frac1r=-4\pi\,\delta^3(\vec r).
$$

To see where it comes from, soften the singularity with a small length $\epsilon$. Differentiating, $\nabla^2(r^2+\epsilon^2)^{-1/2}=-3\epsilon^2(r^2+\epsilon^2)^{-5/2}$. As $\epsilon\to0$ this tends to zero at every $r\neq0$, but its integral over all space does not:

$$
-\int_0^\infty\frac{3\epsilon^2}{(r^2+\epsilon^2)^{5/2}}\,4\pi r^2\,\dd r=-4\pi\left[\frac{r^3}{(r^2+\epsilon^2)^{3/2}}\right]_0^\infty=-4\pi .
$$

The result is spread over a region of size about $\epsilon$. It is a spike of fixed total $-4\pi$, that is, $-4\pi$ times a delta.

## Common mistakes

- **Treating $\delta$ as a function with the value infinity at zero.** That description does not fix the area: $2\delta(x)$ would fit it equally well.
- **Losing the $1/|g'|$ factor**, or the absolute value in it.
- **Squaring it.** The product $\delta(x)\,\delta(x)$ has no meaning in this theory. Likewise $\delta(x^2)$ is undefined, because the zero of $x^2$ is not simple.
- **Multiplying it by a function that jumps at the same point.** $\Theta(x)\,\delta(x)$ depends on how the limit is taken.
- **Simplifying $f(x)\,\delta'(x)$ as if it were $f(0)\,\delta'(x)$.** The correct result is $f(0)\,\delta'(x)-f'(0)\,\delta(x)$. For the delta itself, $f(x)\,\delta(x-a)=f(a)\,\delta(x-a)$ is right.

## Connections

The page uses the [Fourier transform](../fourier-analysis-and-transforms/fourier-transform.md), and [tempered distributions](tempered-distributions.md) put it on firm ground. The response of a linear system to a delta source is its [Green's function](../../differential-equations/greens-functions/greens-functions-for-differential-operators.md), from which the response to any source follows by [convolution](../fourier-analysis-and-transforms/convolution.md). In quantum mechanics, states of [continuous spectrum](continuous-spectrum.md) are normalized to a delta: the plane waves $e^{\mathrm{i}kx}/\sqrt{2\pi}$ satisfy $\langle k|k'\rangle=\delta(k-k')$.

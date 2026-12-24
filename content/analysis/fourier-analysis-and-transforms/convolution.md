---
id: analysis/fourier-analysis-and-transforms/convolution
title: Convolution
summary: An operation combining two functions that becomes a product under Fourier and Laplace transforms.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [convolution, fourier, response-functions]
aliases: [convoluzione]
references:
  - title: "Convolution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Convolution"
    license: "CC-BY-SA-4.0"
    note: "Flip-and-shift definition, algebraic properties, derivative and area rules, cost of fast convolution."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Clap your hands in a church. The sound arriving at your ear now is not only the clap of this instant: it includes what is left of the sound made a tenth of a second ago, plus a fainter remnant of what was made a second ago, and so on. Each past moment contributes its input, weighted by how much of it survives. **Convolution** is the operation that adds up all these contributions. It describes how a linear system turns an input into an output, how a blurred instrument records a sharp signal, and how independent random errors combine. Its great virtue is that the [Fourier transform](fourier-transform.md) turns it into an ordinary product.

## Definition and picture

For functions $f$ and $g$ of a real variable $x$, the convolution is the function

$$
(f*g)(x)=\int_{-\infty}^{\infty} f(y)\,g(x-y)\,\dd y ,
$$

where $y$ is an integration variable of the same kind as $x$. The integral exists for almost every $x$ if both functions are absolutely integrable. If $x$ is a length, the result has the units of $f$ times those of $g$ times metres, the extra length coming from $\dd y$.

To read the formula, plot everything against $y$. The function $g(x-y)$ is $g$ flipped left to right and then moved so that its origin sits at $y=x$. Multiply it by $f(y)$ and take the area under the product. Slide $x$ and repeat: the area as a function of $x$ is the convolution.

If $f$ and $g$ are functions of time that vanish for negative argument, the product is non-zero only for $0<t'<t$ and the limits shrink:

$$
(f*g)(t)=\int_0^t f(t')\,g(t-t')\,\dd t' .
$$

The output at time $t$ depends only on past inputs. This *causal* form is the one used with the [Laplace transform](laplace-transform.md).

## Algebraic properties

Convolution behaves much like multiplication. It is **commutative**: with $u=x-y$, so that $\dd y=-\dd u$ and the limits swap,

$$
\int_{-\infty}^\infty f(y)\,g(x-y)\,\dd y=\int_{-\infty}^\infty f(x-u)\,g(u)\,\dd u=(g*f)(x).
$$

It is also associative and distributes over sums. The **areas multiply**: exchanging the order of integration,

$$
\int(f*g)(x)\,\dd x=\int f(y)\left[\int g(x-y)\,\dd x\right]\dd y=\int f\,\dd y\int g\,\dd u .
$$

A **derivative** can act on either factor, $(f*g)'=f'*g=f*g'$. This explains why convolution smooths: if $g$ is differentiable, so is $f*g$, even where $f$ jumps. The identity element is not an ordinary function but the [Dirac delta](../distributions-and-function-spaces/dirac-delta.md): $f*\delta=f$, which describes a perfect instrument that blurs nothing.

## The convolution theorem

With the convention $\hat f(k)=\int f(x)\,e^{-\mathrm{i}kx}\,\dd x$, write out the transform of $f*g$ and swap the integrals:

$$
\widehat{f*g}(k)=\int f(y)\left[\int g(x-y)\,e^{-\mathrm{i}kx}\,\dd x\right]\dd y .
$$

In the inner integral put $u=x-y$, so $e^{-\mathrm{i}kx}=e^{-\mathrm{i}ky}e^{-\mathrm{i}ku}$. The factor $e^{-\mathrm{i}ky}$ comes out, and the double integral splits in two:

$$
\widehat{f*g}(k)=\int f(y)\,e^{-\mathrm{i}ky}\,\dd y\int g(u)\,e^{-\mathrm{i}ku}\,\dd u=\hat f(k)\,\hat g(k).
$$

The step that matters is that an exponential of a sum is a product of exponentials. The converse, obtained the same way from the inverse transform, says that a product becomes a convolution:

$$
\widehat{fg}(k)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\hat f(q)\,\hat g(k-q)\,\dd q .
$$

The factor $1/2\pi$ belongs to this convention and moves elsewhere in others.

On a computer, convolving two lists of $N$ numbers directly takes about $N^2$ multiplications. Transforming, multiplying and transforming back with the [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md) takes a number proportional to $N\log N$. The discrete transform treats the lists as periodic, so they must be padded with zeros to stop the end wrapping round onto the beginning.

## Worked example: a pulse through a slow detector

A detector responds to a sudden unit input with a signal that fades with a decay time $\tau=1\unit{ms}$. Its response to an instantaneous unit kick is $g(t)=\frac1\tau e^{-t/\tau}$ for $t>0$, which has unit area. Feed in a rectangular pulse of height $5\unit{V}$ and length $T=2\unit{ms}$. While the pulse is on, $0<t<T$,

$$
V(t)=\int_0^t 5\,\frac{1}{\tau}\,e^{-(t-t')/\tau}\,\dd t'=5\left(1-e^{-t/\tau}\right)\unit{V}.
$$

After it ends, the upper limit stays at $T$ and

$$
V(t)=5\left(e^{-(t-T)/\tau}-e^{-t/\tau}\right)\unit{V}=5\left(1-e^{-T/\tau}\right)e^{-(t-T)/\tau}\unit{V}.
$$

The peak, at $t=T$, is $5(1-e^{-2})=4.32\unit{V}$: the detector never reaches the true $5\unit{V}$. The figure shows the same calculation for unit height as a sliding overlap.

![Top: a box pulse of length 2 (dashed) and the flipped, shifted exponential response (solid) at times 1, 2 and 3.5, in units of the decay time; the shaded area under their product is 0.63, 0.86 and 0.19. Bottom: the convolution against time, rising while the pulse lasts and decaying afterwards; a circle, a square and a triangle mark the three times shown above.](../../../figures/analysis/fourier-analysis-and-transforms/convolution-pulse-and-decay.svg)

**Checks.** The two formulas agree at $t=T$. For a very long pulse, $T\gg\tau$, the output reaches $5\unit{V}$. The area of the output must be the product of the areas, $5\unit{V}\times2\unit{ms}\times1=10\unit{V\,ms}$; integrating the two pieces gives $5(T-\tau+\tau e^{-T/\tau})+5\tau(1-e^{-T/\tau})=5T$, as required.

## Two shapes worth remembering

**Two equal boxes give a triangle.** Let $f=1$ for $0\le x\le1$ and $0$ elsewhere. Then $(f*f)(x)$ is the length over which two such boxes overlap: $x$ for $0\le x\le1$, $2-x$ for $1\le x\le2$, and zero otherwise. The inputs jump, the output is continuous.

**Two Gaussians give a Gaussian.** Let $G_\sigma(x)=\frac{1}{\sigma\sqrt{2\pi}}e^{-x^2/(2\sigma^2)}$, of unit area and standard deviation $\sigma$. Its transform is $e^{-\sigma^2k^2/2}$, so the product of two transforms is $e^{-(\sigma_1^2+\sigma_2^2)k^2/2}$ and

$$
G_{\sigma_1}*G_{\sigma_2}=G_\sigma,\qquad \sigma^2=\sigma_1^2+\sigma_2^2 .
$$

A line $3\unit{pm}$ wide seen through an instrument of resolution $4\unit{pm}$ appears $\sqrt{9+16}=5\unit{pm}$ wide, if both profiles are Gaussian. The same rule holds for random errors: the probability density of a sum of two independent variables is the convolution of their densities.

## Common mistakes

- **Forgetting the flip.** The integral of $f(y)\,g(x+y)$ is a *correlation*, not a convolution. For a symmetric $f$ the two agree, which hides the error.
- **Confusing $f*g$ with the product $fg$.** The product at a point uses only the values there; the convolution uses all of them.
- **Adding widths instead of squares.** Gaussian widths add in quadrature. Lorentzian widths, by contrast, do add directly.
- **Using it where it does not apply.** An output is a convolution only if the system is linear and its response does not change with time or position. A saturating detector, or a lens whose blur varies across the image, breaks the rule.
- **Dividing carelessly.** Undoing a blur by computing $\hat f=\widehat{f*g}/\hat g$ amplifies noise wherever $\hat g$ is small.

## Connections

The page builds on the [Fourier transform](fourier-transform.md). A [Green's function](../../differential-equations/greens-functions/greens-functions-for-differential-operators.md) of an equation with constant coefficients solves it by convolution with the source, and the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) spreads its initial data by convolution with a widening Gaussian. Repeated convolution of a density with itself drives the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md). The theorem proved here is also the tool used in the [Parseval and Plancherel theorems](parseval-and-plancherel-theorems.md) and the [sampling theorem](sampling-theorem.md).

---
id: analysis/distributions-and-function-spaces/tempered-distributions
title: Tempered distributions
summary: Continuous linear functionals on rapidly decaying functions, for which the Fourier transform is always defined.
prerequisites: [analysis/distributions-and-function-spaces/dirac-delta]
tags: [distributions, schwartz-space, fourier]
aliases: [distribuzioni temperate]
references:
  - title: "Distribution (mathematics)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Distribution_(mathematics)"
    license: "CC-BY-SA-4.0"
    note: "Tempered distributions: Schwartz space, which functions are tempered, Fourier transform by duality, no general product of distributions."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A thermometer does not read the temperature at a mathematical point. It reports an average over the small region its bulb occupies. A **distribution** is a quantity treated in the same spirit: instead of asking for its value at $x$, we ask what number it gives when averaged against a smooth weight, the *test function*. This change of question has a large reward. Objects with no sensible value at a point, such as the [Dirac delta](dirac-delta.md), become legitimate, everything can be differentiated as often as we like, and constants and plane waves acquire Fourier transforms. **Tempered distributions** are those that grow slowly enough at infinity for the Fourier transform to work on every one of them.

## Test functions: the Schwartz space

The test functions must be harmless in every respect, so that all the trouble can be moved onto them. The **Schwartz space** $\mathcal S(\mathbb R)$ contains the infinitely differentiable, complex-valued functions $\varphi$ for which

$$
\|\varphi\|_{m,n}=\sup_x\left|x^m\,\varphi^{(n)}(x)\right|<\infty\qquad\text{for all integers }m,n\ge0 .
$$

Here $\varphi^{(n)}$ is the $n$-th derivative. In words, the function and all its derivatives fall off faster than any power of $1/|x|$. A sequence $\varphi_j$ tends to zero in $\mathcal S$ when every one of these numbers tends to zero.

- $e^{-x^2}$ belongs to $\mathcal S$, and so does any polynomial times it.
- $e^{-|x|}$ does not: it has a kink at the origin.
- $1/(1+x^2)$ does not: it is smooth but decays only like $x^{-2}$.

The space is closed under the operations we shall need. Differentiating $\varphi$ or multiplying it by $x$ only changes the labels $m,n$. The [Fourier transform](../fourier-analysis-and-transforms/fourier-transform.md) $\hat\varphi(k)=\int\varphi(x)\,e^{-\mathrm{i}kx}\,\dd x$ turns derivatives into powers of $k$ and powers of $x$ into derivatives, so it too maps $\mathcal S$ to itself: fast decay becomes smoothness and smoothness becomes fast decay.

## Definition

A **tempered distribution** $T$ is a linear map that assigns to each $\varphi\in\mathcal S$ a complex number $\langle T,\varphi\rangle$ and is continuous: if $\varphi_j\to0$ in $\mathcal S$, then $\langle T,\varphi_j\rangle\to0$. An equivalent and more practical test is that a constant $C$ and an integer $N$ exist with

$$
|\langle T,\varphi\rangle|\le C\sum_{m,n\le N}\|\varphi\|_{m,n}\qquad\text{for all }\varphi\in\mathcal S .
$$

The set of all of them is the dual space $\mathcal S'(\mathbb R)$. The bracket is linear in both entries, with no complex conjugation, unlike the inner product of [$L^2$](l2-spaces.md).

**Ordinary functions are included.** A function $f$ that is integrable on every finite interval and grows no faster than a polynomial gives $\langle f,\varphi\rangle=\int f(x)\,\varphi(x)\,\dd x$. For the constant $f=1$ the bound can be written out:

$$
\left|\int\varphi\,\dd x\right|\le\sup_x\left[(1+x^2)|\varphi(x)|\right]\int\frac{\dd x}{1+x^2}\le\pi\left(\|\varphi\|_{0,0}+\|\varphi\|_{2,0}\right).
$$

**The delta is included**, since $\langle\delta_a,\varphi\rangle=\varphi(a)$ obeys $|\varphi(a)|\le\|\varphi\|_{0,0}$.

**Fast growth is excluded.** The function $\varphi(x)=e^{-\sqrt{1+x^2}}$ belongs to $\mathcal S$. As $x\to+\infty$ the product $e^x\varphi(x)$ tends to $1$, so $\int e^x\varphi\,\dd x$ diverges, and $e^x$ is not tempered.

**Units.** If $x$ is a length and $\varphi$ a pure number, $\langle f,\varphi\rangle$ has the units of $f$ times metres.

## Derivatives

If $f$ is differentiable, integrating by parts moves the derivative onto the test function, and the boundary terms vanish because $\varphi$ does so at infinity: $\int f'\varphi\,\dd x=-\int f\varphi'\,\dd x$. The right side makes sense for any distribution, so it becomes the definition:

$$
\langle T',\varphi\rangle=-\langle T,\varphi'\rangle .
$$

Every tempered distribution therefore has derivatives of every order, and all of them are tempered. In the same way a product with a smooth function $g$, whose derivatives all grow at most like polynomials, is $\langle gT,\varphi\rangle=\langle T,g\varphi\rangle$.

**Worked example: a kink.** Let $T=|x|$. Splitting the integral at zero and integrating by parts on each half,

$$
\langle T',\varphi\rangle=\int_{-\infty}^0x\,\varphi'\,\dd x-\int_0^\infty x\,\varphi'\,\dd x=-\int_{-\infty}^0\varphi\,\dd x+\int_0^\infty\varphi\,\dd x,
$$

which is the pairing with $\operatorname{sgn}x$, the function equal to $-1$ on the left and $+1$ on the right. Differentiating again,

$$
\langle T'',\varphi\rangle=-\int\operatorname{sgn}(x)\,\varphi'(x)\,\dd x=\varphi(0)+\varphi(0)=2\,\varphi(0).
$$

So $|x|''=2\delta(x)$: a kink whose slope jumps by $2$ has a second derivative concentrated at one point. The figure shows the three stages.

![The kinked function |x|, its derivative sgn(x) and its second derivative, twice a delta (solid lines), each with the test function $\varphi=e^{-x^2}$ (dashed). Each distribution is known through the number it gives when paired with test functions: here 1, 0 and 2.](../../../figures/analysis/distributions-and-function-spaces/distribution-derivatives-of-a-kink.svg)

**Check with numbers.** Take $\varphi=e^{-x^2}$, so $\varphi''=(4x^2-2)e^{-x^2}$. Moving both derivatives onto $\varphi$ gives $\int|x|\,(4x^2-2)\,e^{-x^2}\,\dd x=4\cdot1-2\cdot1=2$, because $\int|x|^3e^{-x^2}\dd x=\int|x|e^{-x^2}\dd x=1$. This equals $2\varphi(0)$.

## Limits of distributions

A sequence $T_j$ converges to $T$ when $\langle T_j,\varphi\rangle\to\langle T,\varphi\rangle$ for every test function. This is how narrow bells of unit area tend to $\delta$. It also gives a meaning to rapid oscillation. The functions $\cos jx$ have no limit at a fixed $x$ unless $x$ is a multiple of $2\pi$, but against $\varphi=e^{-x^2}$ they give $\int\cos(jx)\,e^{-x^2}\,\dd x=\sqrt\pi\,e^{-j^2/4}$, which is $0.652$ for $j=2$ and $0.032$ for $j=4$. As distributions they tend to zero: any smooth average washes the wiggles out. Derivatives respect such limits, since $\langle T_j',\varphi\rangle=-\langle T_j,\varphi'\rangle\to-\langle T,\varphi'\rangle$. A series of distributions may therefore always be differentiated term by term, something that ordinary functions do not allow in general.

## Fourier transforms

For two functions in $\mathcal S$, exchanging the order of integration gives $\int\hat f\,\varphi\,\dd k=\int f\,\hat\varphi\,\dd x$. Again the right side becomes the definition,

$$
\langle\hat T,\varphi\rangle=\langle T,\hat\varphi\rangle ,
$$

which always makes sense because $\hat\varphi\in\mathcal S$. The basic transforms take one line each:

- $\langle\hat\delta,\varphi\rangle=\hat\varphi(0)=\int\varphi\,\dd k$, so $\hat\delta=1$;
- $\langle\hat1,\varphi\rangle=\int\hat\varphi(x)\,\dd x=2\pi\varphi(0)$ by the inversion formula, so $\hat1=2\pi\,\delta(k)$;
- a plane wave is a shifted version of the constant: the transform of $e^{\mathrm{i}k_0x}$ is $2\pi\,\delta(k-k_0)$.

The rule for derivatives survives. The derivative of $\hat\varphi$ is the transform of $-\mathrm{i}x\varphi$, so $\langle\widehat{T'},\varphi\rangle=-\langle T,(\hat\varphi)'\rangle=\langle\hat T,\mathrm{i}k\varphi\rangle$, that is, $\widehat{T'}=\mathrm{i}k\,\hat T$.

**Worked example: the sign function.** Since $(\operatorname{sgn}x)'=2\delta$, its transform $S(k)$ satisfies $\mathrm{i}k\,S=2$. Away from $k=0$ this gives $S=2/(\mathrm{i}k)$. At $k=0$ a term $c\,\delta(k)$ could be added, because $k\,\delta(k)=0$, but $\operatorname{sgn}$ is odd, so $S$ is odd and $c=0$. Hence

$$
\widehat{\operatorname{sgn}}(k)=-2\mathrm{i}\,\mathrm{P}\frac1k ,
$$

where $\mathrm P$ is the *principal value*: the integral leaves out $|k|<\epsilon$ and then $\epsilon\to0$. To test it, take $\varphi=k\,e^{-k^2/2}$. Our formula gives $-2\mathrm{i}\int e^{-k^2/2}\dd k=-2\mathrm{i}\sqrt{2\pi}=-5.013\,\mathrm{i}$. Directly, $\hat\varphi(x)=-\mathrm{i}\sqrt{2\pi}\,x\,e^{-x^2/2}$, and pairing it with $\operatorname{sgn}x$ gives $-\mathrm{i}\sqrt{2\pi}\cdot2$, the same number.

## Common mistakes and limits

- **Multiplying two distributions.** The theory is linear. A product such as $\delta\cdot\delta$ has no meaning, and no general rule can supply one that keeps the usual algebra. Nonlinear equations need extra care.
- **Dividing by $k$ and forgetting the delta.** From $kS=f$ one gets $S$ only up to $c\,\delta(k)$. The step function $\Theta=\frac12(1+\operatorname{sgn})$ shows it: $\hat\Theta=\pi\,\delta(k)+\mathrm P\frac1{\mathrm{i}k}$.
- **Quoting a value at a point.** Two functions that differ at isolated points define the same distribution.
- **Judging by growth alone.** Polynomial growth is sufficient but not necessary: $e^x\cos(e^x)$ is tempered, being the derivative of the bounded function $\sin(e^x)$.

## Connections

This page gives firm ground to the formal rules of the [Dirac delta](dirac-delta.md). It is used wherever a delta is a source, as for [Green's functions](../../differential-equations/greens-functions/greens-functions-for-differential-operators.md), and in quantum mechanics, where the plane waves of the [continuous spectrum](continuous-spectrum.md) are tempered distributions but not states. The chain $\mathcal S\subset L^2\subset\mathcal S'$ is the standard example of a [rigged Hilbert space](rigged-hilbert-spaces.md).

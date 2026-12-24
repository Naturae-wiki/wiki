---
id: analysis/fourier-analysis-and-transforms/fourier-transform
title: Fourier transform
summary: Representation of a function as a continuous superposition of plane waves, the limit of Fourier series.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-series]
tags: [fourier, integral-transform, waves]
aliases: [trasformata di Fourier, integrale di Fourier, antitrasformata di Fourier]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Fourier transform"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fourier_transform"
    license: "CC-BY-SA-4.0"
    note: "Conventions (angular, unitary, ordinary frequency); Gaussian and rectangle pairs; decay at infinity; Plancherel; Gaussian as the equality case of the uncertainty bound."
---

The Fourier transform decomposes a function that does not repeat, such as a single pulse or a localized wave packet, into plane waves of every wavenumber. Where a [Fourier series](fourier-series.md) needs only the harmonics of one fundamental frequency, a non-periodic function needs a continuum of them, and the list of amplitudes becomes a function $\hat f(k)$, the **spectrum** of $f$. The picture to keep in mind is a prism: light goes in as one signal and comes out spread by wavelength, with the brightness at each angle telling how much of that wavelength the signal contained.

Two facts make the transform indispensable. It turns differentiation into multiplication by $\mathrm{i}k$, so linear equations with constant coefficients become algebra; and a function that is narrow in $x$ has a transform that is broad in $k$, which is the mathematics behind the uncertainty relations of wave physics.

## Definition

For a function $f(x)$ of position $x$, the transform and its inverse are

$$
\hat f(k)=\int_{-\infty}^{\infty} f(x)\,e^{-\mathrm{i}kx}\,\dd x,\qquad f(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\hat f(k)\,e^{\mathrm{i}kx}\,\dd k,
$$

where $k$ is the wavenumber in $\mathrm{rad/m}$. The first integral exists for every absolutely integrable $f$, and the inversion formula holds whenever $f$ is also regular enough, for instance piecewise smooth; at a jump the inverse integral returns the midpoint $\tfrac12[f(x^+)+f(x^-)]$, just as a Fourier series does. Both formulas extend to square-integrable functions by a limiting procedure. If $x$ is a time $t$ and $k$ an angular frequency $\omega$, the same formulas apply. Dimensionally $[\hat f]=[f]\,[\mathrm{L}]$, because of the $\dd x$.

Conventions differ between books, and all are in use:

- the one above (angular wavenumber, $1/2\pi$ on the inverse), common in physics;
- the symmetric or unitary one, with $1/\sqrt{2\pi}$ on both integrals;
- the ordinary-frequency one, $\hat f(\xi)=\int f(x)e^{-2\pi\mathrm{i}\xi x}\dd x$ with no prefactors, common in signal processing and mathematics.

Some authors also flip the sign of the exponent. Every formula on this page uses the first convention.

## From series to transform

Let $f$ vanish outside some interval, and repeat it with a period $T$ much larger than that interval. The resulting periodic function has the Fourier series $\sum_n c_n e^{\mathrm{i}k_nx}$ with $k_n=2\pi n/T$ and

$$
c_n=\frac1T\int_{-T/2}^{T/2}f(x)\,e^{-\mathrm{i}k_nx}\,\dd x=\frac{1}{T}\,\hat f(k_n).
$$

The harmonics are spaced by $\Delta k=2\pi/T$, so $1/T=\Delta k/2\pi$ and the series becomes

$$
f(x)=\sum_{n=-\infty}^{\infty}\frac{\Delta k}{2\pi}\,\hat f(k_n)\,e^{\mathrm{i}k_nx}.
$$

This is a Riemann sum. As $T\to\infty$ the spacing $\Delta k$ shrinks to zero and the sum tends to the inverse transform. The function $\hat f$ is therefore the envelope of the series coefficients, rescaled by $T$. For a rectangle of half-width $a=1$ repeated with period $T=10$, the values of $Tc_n$ for $n=1,2,3$ are $1.871$, $1.514$ and $1.009$, exactly $\hat f(k_n)=2\sin(k_na)/k_n$ at $k_n=0.2\pi n$.

## Basic properties

With $\hat f$ the transform of $f$ and $a$ a real constant:

- **Linearity:** the transform of $\alpha f+\beta g$ is $\alpha\hat f+\beta\hat g$.
- **Shift:** $f(x-a)\to e^{-\mathrm{i}ka}\hat f(k)$. Substitute $y=x-a$ in the integral. A translation changes only the phases, never $|\hat f|$.
- **Modulation:** $e^{\mathrm{i}k_0x}f(x)\to\hat f(k-k_0)$, the dual of the shift.
- **Scaling:** $f(ax)\to \frac{1}{|a|}\hat f(k/a)$ for $a\neq 0$. Substitute $y=ax$; for negative $a$ the limits swap, which produces the absolute value.
- **Derivative:** $f'(x)\to \mathrm{i}k\,\hat f(k)$. Integrate by parts; the boundary term $[f e^{-\mathrm{i}kx}]_{-\infty}^{\infty}$ vanishes because $f\to0$. Dually, $x f(x)\to \mathrm{i}\,\hat f'(k)$.
- **Reality:** if $f$ is real, then $\hat f(-k)=\hat f(k)^*$. If $f$ is also even, $\hat f$ is real and even.
- **Convolution and energy:** products and [convolutions](convolution.md) exchange roles, and the integral of $|f|^2$ is preserved up to $2\pi$ ([Plancherel's theorem](parseval-and-plancherel-theorems.md)).

The derivative rule has a useful corollary: smoothness of $f$ means fast decay of $\hat f$. The transform of any absolutely integrable function is continuous and tends to zero as $|k|\to\infty$ (the Riemann–Lebesgue lemma). A function with a jump has $\hat f\sim1/k$, a continuous function with a kink $\hat f\sim1/k^2$, and an infinitely smooth, rapidly decaying function has a transform that falls faster than any power, exactly as for Fourier coefficients.

The scaling rule expresses a trade-off: squeezing $f$ by a factor $a$ stretches $\hat f$ by the same factor. With $\Delta x$ and $\Delta k$ the standard deviations of the distributions $|f|^2$ and $|\hat f|^2$, one can prove $\Delta x\,\Delta k\ge \tfrac12$, with equality only for Gaussians.

## Worked example: the Gaussian

Let $f(x)=e^{-x^2/(2\sigma^2)}$. Completing the square, $-\frac{x^2}{2\sigma^2}-\mathrm{i}kx=-\frac{(x+\mathrm{i}\sigma^2k)^2}{2\sigma^2}-\frac{\sigma^2k^2}{2}$, and shifting the integration line (allowed because the integrand is analytic and decays) gives

$$
\hat f(k)=\int_{-\infty}^{\infty} e^{-x^2/(2\sigma^2)}e^{-\mathrm{i}kx}\dd x=\sigma\sqrt{2\pi}\;e^{-\sigma^2k^2/2},
$$

again a Gaussian, whose width in $k$ is $1/\sigma$.

**Numbers.** For $\sigma=2$, $\hat f(0)=2\sqrt{2\pi}\approx 5.013$, which equals $\int f\,\dd x$, the area under $f$. The probability-like density $|f|^2=e^{-x^2/\sigma^2}$ has standard deviation $\Delta x=\sigma/\sqrt2\approx1.414$, and $|\hat f|^2\propto e^{-\sigma^2k^2}$ has $\Delta k=1/(\sigma\sqrt2)\approx0.354$. The product is $0.500$: the Gaussian sits exactly on the uncertainty bound.

![Left: three Gaussians e to the minus x squared over two sigma squared with sigma = 0.5, 1 and 2. Right: their Fourier transforms sigma times root two pi times e to the minus sigma squared k squared over two. The narrowest function has the widest and lowest transform, and the area under each function equals the height of its transform at k = 0](../../../figures/analysis/fourier-analysis-and-transforms/gaussian-transform-pairs.svg)

The figure shows three Gaussians and their transforms side by side. Halving $\sigma$ doubles the width in $k$ and halves the peak $\hat f(0)$, which tracks the area under $f$.

## Worked example: the rectangle and the exponential

The rectangle $f=1$ for $|x|<a$ and $0$ otherwise gives

$$
\hat f(k)=\int_{-a}^{a}e^{-\mathrm{i}kx}\dd x=\frac{2\sin(ka)}{k},
$$

a sinc function. For $a=1$ and $k=\pi/2$ this is $2/(\pi/2)=4/\pi\approx 1.273$; as $k\to 0$ it tends to $2a$, again the area. Its zeros at $k=\pi/a,2\pi/a,\dots$ move inwards as the rectangle widens. The jumps of the rectangle show up as the slow $1/k$ decay.

The two-sided exponential $f=e^{-a|x|}$, with $a>0$, gives

$$
\hat f(k)=\int_{-\infty}^{0}e^{(a-\mathrm{i}k)x}\dd x+\int_0^{\infty}e^{-(a+\mathrm{i}k)x}\dd x=\frac{1}{a-\mathrm{i}k}+\frac{1}{a+\mathrm{i}k}=\frac{2a}{a^2+k^2},
$$

a Lorentzian. At $a=1$, $k=1$ it equals $1$, which a direct numerical integration confirms. Here $f$ has a kink at $x=0$ and $\hat f$ decays as $1/k^2$. For $a=1$ one finds $\Delta x=1/\sqrt2\approx0.707$ and $\Delta k=1$, so $\Delta x\,\Delta k\approx0.707$, above the Gaussian's $0.5$.

## Checks

- **Value at the origin.** Setting $k=0$ in the definition gives $\hat f(0)=\int f\,\dd x$, and setting $x=0$ in the inverse gives $f(0)=\frac1{2\pi}\int\hat f\,\dd k$. For the rectangle with $a=1$, $\frac1{2\pi}\int\frac{2\sin k}{k}\dd k=\frac{2\pi}{2\pi}=1=f(0)$.
- **Dimensions.** If $f$ is a voltage in volts and $x$ a time in seconds, $\hat f$ is in $\mathrm{V\,s}$; the $\dd k/2\pi$ of the inverse, in $\mathrm{s^{-1}}$, restores volts.
- **Limits.** As $\sigma\to\infty$ the Gaussian tends to the constant $1$ and its transform $\sigma\sqrt{2\pi}e^{-\sigma^2k^2/2}$ becomes an ever taller, narrower spike of fixed area $2\pi$: the transform of a constant is $2\pi\,\delta(k)$.

## Common mistakes

- **Mixing conventions.** A formula copied from a signal-processing text uses $e^{-2\pi\mathrm{i}\xi x}$; dropping it into a physics calculation without converting loses factors of $2\pi$. Always state the convention, and check one known pair, such as the Gaussian, in it.
- **Assuming $\hat f$ is real.** It is real only when $f(-x)=f(x)^*$, for instance for real even functions. In general it carries phases, and the shift rule shows that the phases encode position.
- **Applying the uncertainty bound to any width.** It concerns standard deviations. For the rectangle $\Delta k$ is infinite, because $k^2|\hat f|^2=4\sin^2(ka)$ does not decay and its integral diverges, while the distance between the first zeros, $2\pi/a$, is finite.
- **Transforming functions that are not integrable as if they were.** A constant, $\sin x$ or $e^{\mathrm{i}k_0x}$ has no transform as an ordinary integral.

## Use in physics

A wave packet $\psi(x)=\frac{1}{2\pi}\int\hat\psi(k)e^{\mathrm{i}kx}\dd k$ is a superposition of plane waves, and since $p=\hbar k$ the function $\hat\psi$ is, up to a normalization factor, the momentum-space wave function; the inequality $\Delta x\,\Delta k\ge\frac12$ then becomes $\Delta x\,\Delta p\ge\hbar/2$. In time and frequency, a signal that lasts a short time must contain a broad band of frequencies, which is why a short pulse needs a wide bandwidth.

Under the derivative rule a linear equation such as the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) $\partial_t u=D\,\partial_x^2u$ becomes $\partial_t\hat u=-Dk^2\hat u$, solved by $\hat u(k,t)=\hat u(k,0)e^{-Dk^2t}$: each wavenumber decays on its own, short wavelengths first. For a Gaussian start of width $\sigma_0$ the product of Gaussians gives again a Gaussian, with $\sigma^2(t)=\sigma_0^2+2Dt$. With $\sigma_0=1\unit{mm}$ and $D=1.0\times10^{-9}\unit{m^2/s}$ the width doubles when $2Dt=3\sigma_0^2$, at $t=1500\unit{s}$, about $25$ minutes. Products in $k$ are [convolutions](convolution.md) in $x$, which is how this solution is written with a Green's function.

The transforms of idealized functions such as a constant or a plane wave are treated with the [Dirac delta](../distributions-and-function-spaces/dirac-delta.md) and [tempered distributions](../distributions-and-function-spaces/tempered-distributions.md). A function known only at equally spaced samples is handled by the [sampling theorem](sampling-theorem.md) and, numerically, by the [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md). For functions that start at $t=0$ and may grow, the [Laplace transform](laplace-transform.md) plays the same role.

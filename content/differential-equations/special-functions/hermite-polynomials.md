---
id: differential-equations/special-functions/hermite-polynomials
title: Hermite polynomials
summary: Orthogonal polynomials with Gaussian weight, the eigenfunctions of the quantum harmonic oscillator.
prerequisites: [differential-equations/special-functions/orthogonal-polynomials]
tags: [hermite, harmonic-oscillator, gaussian]
aliases: [polinomi di Hermite]
references:
  - title: "Hermite polynomials"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hermite_polynomials"
    license: "CC-BY-SA-4.0"
    note: "Leading coefficients and weights of the two conventions, and the Hermite functions as Fourier eigenfunctions with eigenvalues (−i)^n."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Pull a marble sitting at the bottom of a smooth bowl to one side and let it go, and it swings back and forth. Its quantum version cannot rest at the bottom. It has a ladder of standing-wave states, each a bell curve multiplied by a polynomial that puts in the wiggles: none in the lowest state, one node in the next, two in the one after. Those polynomials are the **Hermite polynomials** $H_n$. More generally they are the natural polynomials for anything weighted by a Gaussian, which is why they turn up in quantum mechanics, in probability and in laser beams. This page defines them, derives their main relations from one formula, and shows how the oscillator selects them.

## Definition

The Hermite polynomials are the [orthogonal polynomials](orthogonal-polynomials.md) on the whole real line with weight $e^{-x^2}$, where $x$ is a pure number. They are given by the **Rodrigues formula**

$$
H_n(x)=(-1)^n\,e^{x^2}\frac{\dd^n}{\dd x^n}e^{-x^2},\qquad n=0,1,2,\dots
$$

Each derivative of the Gaussian brings down a factor $-2x$, so $H_n$ is a polynomial of degree $n$ with leading term $(2x)^n$. The first few are

$$
H_0=1,\quad H_1=2x,\quad H_2=4x^2-2,\quad H_3=8x^3-12x,\quad H_4=16x^4-48x^2+12 .
$$

They have the parity of $n$, $H_n(-x)=(-1)^nH_n(x)$, and $n$ real, distinct zeros.

## Everything from the generating function

Expand $e^{-(x-t)^2}$ as a Taylor series in $t$. The $n$-th derivative with respect to $t$ at $t=0$ is $(-1)^n$ times the $n$-th derivative of $e^{-x^2}$ with respect to $x$, which is $e^{-x^2}H_n(x)$. Multiplying by $e^{x^2}$ gives the **generating function**

$$
G(x,t)=e^{2xt-t^2}=\sum_{n=0}^\infty H_n(x)\,\frac{t^n}{n!}.
$$

One formula now yields the rest.

- **Derivative.** From $\partial_xG=2t\,G$, comparing powers of $t$: $H_n'=2n\,H_{n-1}$.
- **Recurrence.** From $\partial_tG=(2x-2t)\,G$: $H_{n+1}=2x\,H_n-2n\,H_{n-1}$.
- **Differential equation.** The two together say $H_{n+1}=2xH_n-H_n'$. Differentiate once more and use $H_{n+1}'=2(n+1)H_n$ on the left: $2(n+1)H_n=2H_n+2xH_n'-H_n''$. Hence **Hermite's equation** $y''-2x\,y'+2n\,y=0$.

**Check.** The recurrence gives $H_4=2x(8x^3-12x)-6(4x^2-2)=16x^4-48x^2+12$, as listed.

**Orthogonality and norm.** Multiply two generating functions and the weight, and complete the square:

$$
\int_{-\infty}^\infty G(x,s)\,G(x,t)\,e^{-x^2}\,\dd x=e^{2st}\int_{-\infty}^\infty e^{-(x-s-t)^2}\,\dd x=\sqrt\pi\,e^{2st}=\sqrt\pi\sum_n\frac{2^ns^nt^n}{n!}.
$$

The right side contains only equal powers of $s$ and $t$. The left side is $\sum_{m,n}\frac{s^mt^n}{m!\,n!}\int H_mH_ne^{-x^2}\,\dd x$, so

$$
\int_{-\infty}^\infty H_m(x)\,H_n(x)\,e^{-x^2}\,\dd x=\sqrt\pi\,2^n\,n!\;\delta_{mn}.
$$

## The quantum harmonic oscillator

A particle of mass $m$ moves in the potential $\tfrac12m\omega^2x^2$, where now $x$ is a position in metres and $\omega$ the angular frequency of the [classical oscillator](../../mechanics/oscillations/harmonic-oscillator.md). Its stationary states obey the time-independent [Schrödinger equation](../partial-differential-equations/schrodinger-equation-as-a-pde.md)

$$
-\frac{\hbar^2}{2m}\frac{\dd^2\psi}{\dd x^2}+\tfrac12m\omega^2x^2\,\psi=E\,\psi .
$$

The constants define a length $\ell=\sqrt{\hbar/(m\omega)}$ and an energy $\hbar\omega$. With $\xi=x/\ell$ and $E=\varepsilon\,\hbar\omega$, both pure numbers, the equation becomes $\psi''+(2\varepsilon-\xi^2)\,\psi=0$, with primes for $\dd/\dd\xi$.

**Take out the Gaussian.** For large $|\xi|$ the equation is close to $\psi''=\xi^2\psi$, whose decaying solution behaves as $e^{-\xi^2/2}$. Set $\psi=h(\xi)\,e^{-\xi^2/2}$. Then

$$
h''-2\xi\,h'+(2\varepsilon-1)\,h=0 .
$$

**Why the energy is quantized.** Insert $h=\sum a_k\xi^k$ and collect the terms in $\xi^k$:

$$
a_{k+2}=\frac{2k+1-2\varepsilon}{(k+1)(k+2)}\,a_k .
$$

For large $k$ the ratio tends to $2/k$, the same as in the series of $e^{\xi^2}$. An endless series would therefore make $\psi$ grow like $e^{+\xi^2/2}$, which cannot be normalized. The series must stop at some $k=n$, so $2\varepsilon=2n+1$, and the equation for $h$ is then Hermite's. Using the norm above, with $\dd x=\ell\,\dd\xi$,

$$
E_n=\hbar\omega\left(n+\tfrac12\right),\qquad \psi_n(x)=\frac{1}{\sqrt{2^n\,n!\,\sqrt\pi\,\ell}}\;H_n\!\left(\frac x\ell\right)e^{-x^2/(2\ell^2)} .
$$

The levels are equally spaced, and the lowest is not zero: a particle at rest at the bottom would have both a definite position and a definite momentum, which the uncertainty principle forbids. The factor $\ell^{-1/2}$ gives $|\psi_n|^2$ the units of an inverse length, as a probability per unit length requires.

![Left: the first four oscillator states, each drawn at the height of its energy inside the parabolic potential (dashed); dots mark the nodes, which are the zeros of the Hermite polynomials, and each curve leaks a little beyond the parabola. Right: probability density of the state n = 10 (solid), whose oscillations follow on average the classical density (dashed), largest near the turning points.](../../../figures/differential-equations/special-functions/hermite-oscillator-states.svg)

## Worked example: a vibrating molecule

Near its equilibrium length the bond of hydrogen chloride acts like a spring. Its harmonic frequency corresponds to a wavenumber of $2991\unit{cm^{-1}}$, so $\omega=5.63\times10^{14}\unit{rad/s}$, and the mass to use is the reduced mass, $1.627\times10^{-27}\unit{kg}$ for $^1\mathrm{H}^{35}\mathrm{Cl}$.

- **Level spacing:** $\hbar\omega=1.0546\times10^{-34}\times5.63\times10^{14}=5.94\times10^{-20}\unit{J}=0.371\unit{eV}$. At $300\unit{K}$ the thermal energy $k_BT$ is $0.026\unit{eV}$, so almost every molecule is in the lowest state.
- **Zero-point energy:** half the spacing, $0.185\unit{eV}$.
- **Length scale:** $\ell=\sqrt{\hbar/(m\omega)}=1.07\times10^{-11}\unit{m}=10.7\unit{pm}$, about a twelfth of the bond length of $127\unit{pm}$.
- **Nodes:** for $n=2$, $H_2=4\xi^2-2$ vanishes at $\xi=\pm1/\sqrt2$, so the nodes lie $7.6\unit{pm}$ on either side of the equilibrium.

A classical oscillator with energy $E_n$ turns back at $|x|=\ell\sqrt{2n+1}$, where the potential equals $E_n$. The quantum state does not stop there. In the ground state the probability of being beyond $|\xi|=1$ is $\frac{2}{\sqrt\pi}\int_1^\infty e^{-\xi^2}\,\dd\xi=0.157$, about one chance in six.

**Classical limit.** For $n=10$ the probability outside has dropped to $0.060$. Averaged over its rapid oscillations, the density approaches the classical one, $1/(\pi\sqrt{A^2-x^2})$ with $A=\ell\sqrt{2n+1}$, as the right panel of the figure shows: a swinging body is most likely to be found where it moves slowest.

## Hermite functions and the Fourier transform

Measure lengths in units of $\ell$, so that $\psi_n(x)\propto H_n(x)\,e^{-x^2/2}$. The relation $H_{n+1}=2xH_n-H_n'$ becomes a raising rule,

$$
\left(x-\frac{\dd}{\dd x}\right)H_n\,e^{-x^2/2}=H_{n+1}\,e^{-x^2/2}.
$$

Under the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) $\hat f(k)=\int f(x)\,e^{-\mathrm ikx}\,\dd x$, multiplication by $x$ turns into $\mathrm i\,\dd/\dd k$ and $\dd/\dd x$ into multiplication by $\mathrm ik$. So the raising operator turns into $-\mathrm i\left(k-\frac{\dd}{\dd k}\right)$: the same operator in $k$, times $-\mathrm i$. The Gaussian transforms into $\sqrt{2\pi}\,e^{-k^2/2}$. Applying the rule $n$ times,

$$
\hat\psi_n(k)=\sqrt{2\pi}\,(-\mathrm i)^n\,\psi_n(k).
$$

Each Hermite function is its own Fourier transform up to a constant. This is why the oscillator looks the same in position and in momentum, as expected from an energy quadratic in both.

## Common mistakes

- **Mixing two conventions.** Probability theory uses $He_n(x)=2^{-n/2}H_n(x/\sqrt2)$, with leading coefficient one and weight $e^{-x^2/2}$, that of the [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md). So $He_2=x^2-1$, not $4x^2-2$.
- **Confusing the weight with the Gaussian in $\psi_n$.** The state contains $e^{-\xi^2/2}$; the weight $e^{-\xi^2}$ appears in the product of two states.
- **Forgetting $\ell$.** $H_n$ takes $x/\ell$. A polynomial of a length in metres has no meaning.
- **Taking the oscillator literally for real bonds.** The spacing is exactly uniform for a parabola, but not for a real bond. The observed first absorption band of hydrogen chloride is centred at $2886\unit{cm^{-1}}$, below $2991$, because the true potential flattens as the bond stretches.

## Connections

This page specializes the theory of [orthogonal polynomials](orthogonal-polynomials.md) and uses the series argument that also fixes the [Legendre polynomials](legendre-polynomials.md). The vibrational levels of molecules rest on the [Born–Oppenheimer approximation](../../atomic-molecular-optical-physics/molecules/born-oppenheimer-approximation.md), and the [WKB approximation](../../analysis/variational-and-asymptotic-methods/wkb-approximation.md), designed for large $n$, happens to give the oscillator's levels exactly. In quantum field theory every mode of a free field is an oscillator of this kind.

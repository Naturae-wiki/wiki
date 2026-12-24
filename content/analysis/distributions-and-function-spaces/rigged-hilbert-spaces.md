---
id: analysis/distributions-and-function-spaces/rigged-hilbert-spaces
title: Rigged Hilbert spaces
summary: A triple of spaces giving rigorous meaning to Dirac's generalized eigenvectors.
prerequisites: [analysis/distributions-and-function-spaces/continuous-spectrum, analysis/distributions-and-function-spaces/tempered-distributions]
tags: [rigged-hilbert-space, gelfand-triple, dirac-notation]
aliases: [spazi di Hilbert equipaggiati, terne di Gelfand]
references:
  - title: "Rigged Hilbert space"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rigged_Hilbert_space"
    license: "CC-BY-SA-4.0"
    note: "Definition of the Gelfand triple, topology, embedding in the dual, Schwartz space example."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Physicists write $|x\rangle$ for a particle exactly at $x$ and $|k\rangle$ for one with exactly the wavenumber $k$, and compute with them as if they were vectors. They are not states: neither can be normalized, so neither belongs to the [Hilbert space](hilbert-spaces.md). Yet the calculations give right answers. A **rigged Hilbert space** explains why. "Rigged" is meant as for a ship: equipped with what it needs to sail. The Hilbert space is equipped with a smaller space of very well-behaved vectors on one side and a larger space of generalized vectors on the other. The good vectors are those we can compute with freely; the generalized ones, including $|x\rangle$ and $|k\rangle$, are known by the numbers they give on the good ones.

## The triple

A rigged Hilbert space, or **Gelfand triple**, is a chain

$$
\Phi\subset\mathcal H\subset\Phi' .
$$

- $\mathcal H$ is a Hilbert space with inner product $\langle\cdot,\cdot\rangle$, linear in the second entry.
- $\Phi$ is a dense subspace of $\mathcal H$ with its own, stricter notion of convergence: whatever converges in $\Phi$ also converges in $\mathcal H$, but not the other way round.
- $\Phi'$ is the space of continuous linear functionals on $\Phi$: rules that assign a number to each $\phi\in\Phi$, linearly, and send sequences converging to zero in $\Phi$ to numbers converging to zero.

The standard example, for a particle on a line, is

$$
\mathcal S(\mathbb R)\subset L^2(\mathbb R)\subset\mathcal S'(\mathbb R),
$$

where $\mathcal S$ contains the smooth functions that, with all their derivatives, decay faster than any power, and $\mathcal S'$ the [tempered distributions](tempered-distributions.md).

**Why $\mathcal H$ sits inside $\Phi'$.** Each $\psi\in\mathcal H$ defines the functional $\phi\mapsto\langle\psi,\phi\rangle$. By the Cauchy–Schwarz inequality $|\langle\psi,\phi\rangle|\le\|\psi\|\,\|\phi\|$, and $\|\phi\|\to0$ whenever $\phi\to0$ in $\Phi$, so it is continuous. Different $\psi$ give different functionals because $\Phi$ is dense. For $\mathcal S$ the needed estimate is explicit:

$$
\|\phi\|^2=\int\frac{(1+x^2)|\phi|^2}{1+x^2}\,\dd x\le\pi\,\Big(\sup_x\,(1+x^2)|\phi(x)|\Big)^2 .
$$

## A smaller space has a larger dual

Why does shrinking the space of vectors enlarge the space of functionals? Because a functional has fewer and tamer sequences on which it must behave. The delta shows it. The rule $\phi\mapsto\phi(0)$ is linear, but in the $L^2$ norm it is not continuous. Take $\phi_n(x)=e^{-n^2x^2}$:

$$
\phi_n(0)=1\ \text{ for all }n,\qquad\|\phi_n\|^2=\int e^{-2n^2x^2}\,\dd x=\frac1n\sqrt{\frac\pi2}\;\longrightarrow\;0 .
$$

At $n=100$ the norm is $0.112$ and at $n=10\,000$ it is $0.011$, while the value at zero stays $1$. So no $\psi\in L^2$ can reproduce the delta. In $\mathcal S$ this sequence does *not* converge to zero, because its largest value stays $1$, so there the delta is continuous.

There is a concrete way to see the three layers. Expand in the [Hermite functions](../../differential-equations/special-functions/hermite-polynomials.md) $h_n(x)$, the normalized states of the harmonic oscillator, and look at the coefficients $c_n$:

- $\phi\in\mathcal S$ when $c_n$ decays faster than every power of $1/n$;
- $\psi\in L^2$ when $\sum|c_n|^2$ is finite;
- $T\in\mathcal S'$ when $|c_n|$ grows no faster than some power of $n$.

For the delta $c_n=h_n(0)$, which is zero for odd $n$ and has $|c_n|^2\approx\frac{\sqrt2}{\pi\sqrt n}$ for large even $n$. The sum of these diverges slowly: it is $3.5$ up to $n=60$, $14.2$ up to $n=1000$ and $28.5$ up to $n=4000$. The figure shows one vector of each kind.

![Left: the nested spaces, with a typical element of each. Right: size of the even Hermite coefficients, on a logarithmic scale, for a Gaussian (triangles, falling geometrically), for a box function equal to 1 for $|x|<1$ (squares, falling slowly but square summable) and for the delta (circles, falling too slowly to be square summable). How fast the coefficients decay decides the layer.](../../../figures/analysis/distributions-and-function-spaces/gelfand-triple-hermite-coefficients.svg)

## Generalized eigenvectors

Let $A$ be a self-adjoint operator that maps $\Phi$ into itself continuously. For $\Phi=\mathcal S$ this holds for position $\hat x$, momentum $\hat p=-\mathrm{i}\hbar\,\dd/\dd x$ and the oscillator Hamiltonian. A functional $\langle\lambda|\in\Phi'$, not zero, is a **generalized eigenvector** with eigenvalue $\lambda$ if

$$
\langle\lambda|A\phi\rangle=\lambda\,\langle\lambda|\phi\rangle\qquad\text{for all }\phi\in\Phi .
$$

This moves $A$ onto the good vector, just as the derivative of a distribution is moved onto the test function.

**Position.** Let $\langle x_0|\phi\rangle=\phi(x_0)$. Then $\langle x_0|\hat x\phi\rangle=x_0\,\phi(x_0)=x_0\,\langle x_0|\phi\rangle$.

**Momentum.** Let $\langle k|\phi\rangle=\frac1{\sqrt{2\pi}}\int e^{-\mathrm{i}kx}\phi(x)\,\dd x$. Integrating by parts, with no boundary terms because $\phi$ vanishes at infinity,

$$
\langle k|\hat p\phi\rangle=\frac{-\mathrm{i}\hbar}{\sqrt{2\pi}}\int e^{-\mathrm{i}kx}\phi'(x)\,\dd x=\frac{\mathrm{i}\hbar}{\sqrt{2\pi}}\int(-\mathrm{i}k)\,e^{-\mathrm{i}kx}\phi(x)\,\dd x=\hbar k\,\langle k|\phi\rangle .
$$

**Bras and kets.** Functionals linear in $\phi$ are bras. The kets $|\lambda\rangle$ are the matching *antilinear* functionals, $\phi\mapsto\langle\phi|\lambda\rangle=\langle\lambda|\phi\rangle^*$. Some authors use a second dual space, $\Phi^\times$, for them.

## The completeness theorem

Two examples do not make a theory. The general result is the **nuclear spectral theorem** of Gelfand and Maurin: if $\Phi$ is also a *nuclear* space, a technical condition that $\mathcal S$ satisfies, then every such $A$ has a complete set of generalized eigenvectors. For $\phi\in\Phi$ and a suitable measure $\mu$ on the spectrum,

$$
\phi=\int|\lambda\rangle\langle\lambda|\phi\rangle\,\dd\mu(\lambda) .
$$

If a value $\lambda$ has several independent eigenvectors, a sum over them is understood. The measure treats both kinds of spectrum alike: over a discrete part the integral is a sum over eigenvectors, over a [continuous part](continuous-spectrum.md) it is a true integral. This is the precise meaning of Dirac's $\int|x\rangle\langle x|\,\dd x=1$.

## Worked example

Take $\phi(x)=e^{-x^2/2}$, with $x$ in units of some fixed length. It lies in $\mathcal S$. Using $\int e^{-\mathrm{i}kx}e^{-x^2/2}\,\dd x=\sqrt{2\pi}\,e^{-k^2/2}$,

$$
\langle k|\phi\rangle=e^{-k^2/2},\qquad\langle x_0|\phi\rangle=e^{-x_0^2/2} .
$$

At $k=2$ the amplitude is $e^{-2}=0.135$, and at $x_0=1$ it is $e^{-1/2}=0.607$. Both are ordinary finite numbers, although neither bra is a normalizable state.

**Check of completeness.** Rebuild $\phi$ from its momentum amplitudes and evaluate it at $x_0=1$:

$$
\int\langle x_0|k\rangle\langle k|\phi\rangle\,\dd k=\int\frac{e^{\mathrm{i}kx_0}}{\sqrt{2\pi}}\,e^{-k^2/2}\,\dd k=e^{-x_0^2/2}=0.607 ,
$$

the value found directly. Probabilities still require the normalized state: here $\|\phi\|^2=\sqrt\pi$, so densities must be divided by it.

## Limits and common mistakes

- **$|x\rangle$ is still not a state.** The triple gives it a precise meaning, but no system can be prepared in it. $\langle x|x'\rangle=\delta(x-x')$ is a distribution in $x$ and $x'$, not a number for each pair.
- **Not every $\psi\in\mathcal H$ can be paired with $\langle x_0|$.** A general $L^2$ function has no value at a point. The pairing is guaranteed only on $\Phi$.
- **The choice of $\Phi$ matters.** It must suit the operator. The Coulomb Hamiltonian, singular at the origin, does not map $\mathcal S$ into itself. With $\Phi$ too small, $\Phi'$ contains unwanted solutions: $e^{\kappa x}$ with real $\kappa$ solves the momentum equation with an imaginary eigenvalue. It is not in $\mathcal S'$, but it is in the dual of the smooth functions that vanish outside a finite interval.
- **Resonances need another triple.** *Gamow states*, which describe decay with complex energies, grow exponentially in space and so are not tempered. They can be treated with a different choice of $\Phi$.
- **It is not the only rigorous route.** The spectral theorem with projectors gives the same probabilities without generalized eigenvectors. What the triple adds is a justification of Dirac's shorter calculations.

## Connections

The page joins three others: [Hilbert spaces](hilbert-spaces.md) provide the middle, [tempered distributions](tempered-distributions.md) the outer layer, and the [continuous spectrum](continuous-spectrum.md) the need for it. It is the mathematical basis for the continuous labels in [Dirac notation](../../quantum-mechanics/postulates-and-formalism/dirac-notation.md). When a spectrum is purely discrete, all eigenvectors lie in $\mathcal H$ and the ordinary Hilbert space is enough.

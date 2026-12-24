---
id: statistical-mechanics/critical-phenomena/on-models
title: O(n) models
summary: Spin models with continuous O(n) symmetry, including XY and Heisenberg models.
prerequisites: [statistical-mechanics/critical-phenomena/renormalization-group-and-universality]
tags: [statistical-mechanics, on-models, xy-model, heisenberg-model, continuous-symmetry]
aliases: ["modelli O(n)", modello a n vettori, modello di Heisenberg classico]
references:
  - title: n-vector model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/N-vector_model
    license: CC-BY-SA-4.0
    note: Checked the definition with unit classical spins, the special cases n = 0 to 4 and the attribution to H. E. Stanley (1968).
  - title: Mermin–Wagner theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mermin%E2%80%93Wagner_theorem
    license: CC-BY-SA-4.0
    note: Checked the statement and conditions of the theorem, the 1966 date and the spin-wave argument.
  - title: Universality class
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Universality_class
    license: CC-BY-SA-4.0
    note: Source of the three-dimensional exponents for n = 0, 1, 2, 3 and of the formulas for the spherical model.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [Ising model](ising-model.md) allows a spin only two directions. In many magnets the moments can turn freely, in a plane or in space, and in a superfluid the ordering quantity is a complex number with a phase that can take any value. The O(n) models, introduced in this general form by H. Eugene Stanley in 1968, describe all these cases. They replace the two-valued spin by an arrow with $n$ components, and they show what changes when a symmetry is continuous.

## The idea in words

Place an arrow of fixed length on every site of a lattice, and let neighbours prefer to be parallel. If the arrows are confined to a line, reversing a region requires a sharp wall in which neighbours are opposite, and this costs energy along the entire wall. If they can rotate, the reversal can be spread out. Each arrow is turned slightly with respect to the one before, and the total cost becomes small when the turn is gradual.

Slow twists are therefore cheap, and thermal agitation excites many of them. They weaken the order. In three dimensions order survives at low temperature. In one and two dimensions the slow twists win, and a continuous symmetry prevents magnetization at any temperature above zero.

## Precise statement

On each site $i$ of a $d$-dimensional lattice sits a classical vector $\vec S_i$ with $n$ real components and $|\vec S_i|=1$. The energy is

$$
E=-J\sum_{\langle ij\rangle}\vec S_i\cdot\vec S_j-\vec h\cdot\sum_i\vec S_i
$$

Each pair of nearest neighbours $\langle ij\rangle$ is counted once, $J>0$ is the coupling and $\vec h$ the field, both in joules. The averages use the weight $e^{-E/k_\text{B}T}$, integrated over all directions of the arrows. At $\vec h=0$ the energy does not change if all arrows are rotated or reflected together. These operations are the $n\times n$ orthogonal matrices, which form the group $\mathrm O(n)$. The order parameter is the vector $\vec m=\langle\vec S_i\rangle$.

| $n$ | Name | Systems in the same class |
|---|---|---|
| 0 (as a limit) | self-avoiding walk | long flexible polymers in a good solvent |
| 1 | Ising | fluids, uniaxial magnets |
| 2 | XY | easy-plane magnets, superfluid helium-4 |
| 3 | Heisenberg | isotropic magnets |
| $\infty$ | spherical | exactly solvable limit |

For $n=2$, writing $\vec S_i=(\cos\theta_i,\sin\theta_i)$ turns each bond into $-J\cos(\theta_i-\theta_j)$. A superfluid belongs here because its order parameter is a complex number, which has two real components.

## Mean-field transition

In [mean-field theory](mean-field-theory.md) each arrow feels the field $zJ\vec m$, where $z$ is the number of neighbours. A free arrow in a weak field $\vec h_\text{eff}$ has the average component $\langle S_\parallel^2\rangle h_\text{eff}/k_\text{B}T$ along it. The components satisfy $\sum_aS_a^2=1$ and are equivalent, so $\langle S_\parallel^2\rangle=1/n$. A small spontaneous $m$ requires $m=zJm/(nk_\text{B}T)$, which gives

$$
T_\text{c}^\text{MF}=\frac{zJ}{nk_\text{B}}
$$

More components mean less effective coupling and a lower $T_\text{c}$. On the simple cubic lattice this gives $k_\text{B}T_\text{c}/J=6,\,3,\,2$ for $n=1,2,3$. Simulations give about $4.51$, $2.20$ and $1.44$.

## Slow twists destroy order for $d\le2$

Assume that at low temperature almost all arrows point along one axis, and test whether this is consistent. Write $\vec S_i=(\sqrt{1-\pi_i^2},\,\vec\pi_i)$, where $\vec\pi_i$ collects the $n-1$ small transverse components. To second order $\vec S_i\cdot\vec S_j\approx1-\tfrac12|\vec\pi_i-\vec\pi_j|^2$, so the energy above the ground state is

$$
\Delta E=\frac J2\sum_{\langle ij\rangle}|\vec\pi_i-\vec\pi_j|^2=\frac J2\sum_{\vec k}\epsilon_k|\vec\pi_k|^2,\qquad \epsilon_k=2\sum_{\mu=1}^d(1-\cos k_\mu)
$$

The second form uses normalized Fourier components on a periodic lattice, with wavevector $\vec k$ in units of the inverse spacing. Each mode is a quadratic term. By the *equipartition theorem* (mean energy $\tfrac12k_\text{B}T$ per quadratic term) each of its $n-1$ components has mean square $k_\text{B}T/(J\epsilon_k)$. For $N$ sites, the mean square of one transverse component at a site is

$$
\langle\pi_a^2\rangle=\frac{k_\text{B}T}{J}\,\frac1N\sum_{\vec k\ne0}\frac1{\epsilon_k}
\approx\frac{k_\text{B}T}{J}\int\frac{\dd^dk}{(2\pi)^d}\,\frac1{\epsilon_k}
$$

and $m\approx1-\tfrac{n-1}2\langle\pi_a^2\rangle$. For small $k$, $\epsilon_k\approx k^2$: long waves cost almost nothing. These soft modes are called **Goldstone modes**, or spin waves in a magnet. Since $\dd^dk\propto k^{d-1}\dd k$, the integrand behaves as $k^{d-3}$ near zero. The integral is finite for $d>2$. In a finite sample of side $\mathcal L$ spacings the smallest $k$ is about $2\pi/\mathcal L$, and the fluctuation grows as $\ln\mathcal L$ for $d=2$ and as $\mathcal L$ for $d=1$. The assumed order is then inconsistent for a large sample.

N. David Mermin and Herbert Wagner proved a rigorous version in 1966, using an inequality due to Bogoliubov. With short-range interactions, a continuous symmetry is not spontaneously broken at $T>0$ for $d\le2$. The Ising model escapes because $n-1=0$: it has no transverse directions.

![Left: mean square transverse component, in units of kT/J, against lattice side; it grows without limit in one dimension (squares) and logarithmically in two (circles) and saturates near 0.25 in three (triangles). Right: correlation length of the chain; exponential in J/kT for n = 1 (dashed), only linear for n = 2 (dotted) and n = 3 (solid)](../../../figures/statistical-mechanics/critical-phenomena/on-model-soft-modes.svg)

## Exact solution of the chain

In one dimension at zero field the direction of each arrow relative to the previous one is independent of all the others. Let $K=J/k_\text{B}T$ and let $A_n(K)=\langle\vec S_i\cdot\vec S_{i+1}\rangle$. For $n=3$ the cosine $u$ of the relative angle is uniformly distributed without coupling, so

$$
A_3=\frac{\int_{-1}^1u\,e^{Ku}\,\dd u}{\int_{-1}^1e^{Ku}\,\dd u}=\coth K-\frac1K
$$

For $n=1$ the average is $\tanh K$, and for $n=2$ it is a ratio of modified Bessel functions, $I_1(K)/I_0(K)$. Averaged over the last arrow, the component perpendicular to the previous one vanishes. Each further site therefore multiplies the correlation by $A_n$:

$$
\langle\vec S_i\cdot\vec S_{i+r}\rangle=A_n^r=e^{-r/\xi},\qquad \xi=-\frac1{\ln A_n}
$$

For large $K$ and $n\ge2$, $A_n\approx1-(n-1)/(2K)$, so $\xi\approx2K/(n-1)$. For the Ising chain $\xi\approx\tfrac12e^{2K}$. At $K=5$ the three correlation lengths are $1.1\times10^4$, $8.9$ and $4.5$ spacings for $n=1,2,3$. The freedom to twist reduces the correlation enormously.

## Exponents in three dimensions

| $n$ | $\nu$ | $\beta$ | $\gamma$ | $\alpha$ |
|---|---|---|---|---|
| 0 | 0.5876 | 0.3029 | 1.1570 | 0.237 |
| 1 | 0.6300 | 0.3264 | 1.2371 | 0.110 |
| 2 | 0.6718 | 0.3487 | 1.3179 | −0.015 |
| 3 | 0.7112 | 0.3689 | 1.3960 | −0.134 |
| $\infty$ | 1 | 1/2 | 2 | −1 |

All vary smoothly with $n$. The sign of $\alpha$ changes between $n=1$ and $n=2$, so the heat capacity diverges in the Ising class and has a finite cusp for $n\ge2$. The [renormalization group](renormalization-group-and-universality.md) reproduces the trend. To first order in $\epsilon=4-d$, a known result quoted here without proof is $\nu\approx\tfrac12+\frac{n+2}{4(n+8)}\epsilon$, which gives $0.583$, $0.600$ and $0.614$ for $n=1,2,3$ at $\epsilon=1$.

## Worked example

**Three dimensions.** On the infinite simple cubic lattice the integral equals $0.2527$. At $k_\text{B}T=0.5J$ the Heisenberg model has $m\approx1-0.2527\times0.5=0.874$, and the XY model $m\approx1-\tfrac12\times0.126=0.937$. Both corrections are proportional to $T$. In the Ising model, where a reversed spin costs $12J$, the loss of order is exponentially small.

**Two dimensions.** The lattice sum is close to $\frac1{2\pi}\ln\mathcal L+0.049$. At $k_\text{B}T=0.5J$, $\langle\pi_a^2\rangle$ reaches $1$, where the approximation has certainly failed, for $\ln\mathcal L=2\pi(2-0.049)=12.3$. This is $\mathcal L\approx2\times10^5$ spacings, or about $0.06\unit{mm}$ for a spacing of $0.3\unit{nm}$. The logarithm is so slow that a small cold sample can appear ordered.

## Checks

**Dimensions.** $J/k_\text{B}T$ and $\langle\pi_a^2\rangle$ are pure numbers, and $\xi$ is in spacings.

**High temperature.** For $K\to0$, $\coth K-1/K\to K/3$ and $I_1/I_0\to K/2$, in agreement with the factor $1/n$ of the mean-field section.

**Scaling relations.** For $n=3$, $\alpha+2\beta+\gamma=-0.134+0.738+1.396=2.000$, and $2-3\nu=-0.134$.

## Common mistakes

- **Confusing $n$ with $d$.** Arrows with three components can sit on a two-dimensional lattice.
- **Concluding that nothing happens for $d=2$.** The theorem excludes a magnetization, not every transition. For $n=2$ there is a transition to a phase in which correlations decay as a power of the distance.
- **Applying the theorem to real films without care.** Small anisotropies select preferred directions and make the symmetry discrete, so order becomes possible.
- **Treating these spins as quantum operators.** They are classical vectors. Quantum effects change $T_\text{c}$ and the low-temperature laws. They do not change the exponents at a transition with $T_\text{c}>0$.

## Connections

The models supply the standard representatives of the classes on the [universality](universality.md) page. The two-dimensional XY model, with its vortices, leads to the *Berezinskii-Kosterlitz-Thouless transition*. Soft modes of a broken continuous symmetry reappear as sound-like excitations in superfluids, and in particle physics as *Goldstone bosons*.

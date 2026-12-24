---
id: quantum-mechanics/path-integral/propagator
title: Propagator
summary: The amplitude for a particle to go from one point to another in a given time, the kernel of time evolution.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/schrodinger-equation
  - quantum-mechanics/postulates-and-formalism/position-and-momentum-representations
tags: [quantum-mechanics, propagator, time-evolution, wave-packets, green-function]
aliases: [propagatore, nucleo di evoluzione temporale]
references:
  - title: Propagator
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Propagator
    license: CC-BY-SA-4.0
    note: Checked the definition as a transition amplitude, its role as kernel of the evolution, the link with the Green's function and the two uses of the name.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) tells how a wave function changes from one instant to the next. The propagator is the finished result of that evolution. It is a function of two points and a time interval, and it answers one question: if the particle starts at $x'$, what is the amplitude to find it at $x$ after a time $t$? Once this function is known, the future of every initial state follows from a single integral.

## The idea in words

Think of the initial wave function as a collection of point sources, one at each position $x'$, with strength $\psi(x',0)$. Each source sends out its own wave. Because the Schrödinger equation is linear, the waves do not disturb one another, and the wave function at a later time is their sum. The propagator is the wave sent out by a source of unit strength.

The same idea appears in optics, where every point of a wavefront acts as a source ([Huygens-Fresnel principle](../../optics/wave-optics/huygens-fresnel-principle.md)), and in the theory of diffusion, where the source is a drop of ink. The quantum case differs from the ink in one respect: the contributions are complex numbers, so they can cancel.

## Precise statement

Consider a particle of mass $m$ on a line, with a Hamiltonian $H = \hat p^2/2m+V(\hat x)$ that does not depend on time. The solution of the Schrödinger equation is $|\psi(t)\rangle = U(t)|\psi(0)\rangle$ with the **evolution operator** $U(t) = e^{-\mathrm iHt/\hbar}$. The **propagator** is its matrix element between position eigenkets:

$$
K(x,t;x') = \langle x|\,e^{-\mathrm iHt/\hbar}\,|x'\rangle
$$

Inserting the completeness relation $\int|x'\rangle\langle x'|\,\dd x' = \mathbb 1$ into $\langle x|U(t)|\psi(0)\rangle$ gives

$$
\psi(x,t) = \int K(x,t;x')\,\psi(x',0)\,\dd x'
$$

Integrals run over the whole line. In one dimension $K$ is measured in $\mathrm{m^{-1}}$. If the clock starts at $t'$ instead of $0$, $t$ is replaced by $t-t'$.

## General properties

- **Initial condition.** $U(0) = \mathbb 1$, so $K(x,0;x') = \langle x|x'\rangle = \delta(x-x')$, the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md).
- **Equation of motion.** Differentiating $U$ gives $\mathrm i\hbar\,\partial_tK = \big[-\tfrac{\hbar^2}{2m}\partial_x^2+V(x)\big]K$. As a function of $x$ and $t$, $K$ is the solution that starts as a delta at $x'$.
- **Composition.** Since $U(t_2+t_1) = U(t_2)U(t_1)$, inserting the identity between the two factors gives
$$
K(x,t_2+t_1;x') = \int K(x,t_2;y)\,K(y,t_1;x')\,\dd y
$$
The particle must be somewhere at the intermediate time, and the amplitudes for all possible places $y$ are added.
- **Reversal.** $U(t)^\dagger = U(-t)$, so $K(x',-t;x) = K(x,t;x')^*$.
- **Expansion in stationary states.** If $H$ has discrete energies $E_n$ with orthonormal eigenfunctions $\phi_n(x)$, inserting $\sum_n|E_n\rangle\langle E_n| = \mathbb 1$ gives
$$
K(x,t;x') = \sum_n\phi_n(x)\,\phi_n^*(x')\,e^{-\mathrm iE_nt/\hbar}
$$

The last formula shows that the propagator contains all the energies and all the eigenfunctions. Knowing $K$ and solving the stationary problem are equivalent tasks. For example, setting $x = x'$ and integrating over $x$ leaves $\sum_ne^{-\mathrm iE_nt/\hbar}$, because each $\phi_n$ is normalized. The frequencies present in this function of time are the energy levels divided by $\hbar$.

## Derivation: the free particle

With $V = 0$ the momentum eigenkets are also energy eigenkets, with energy $p^2/2m$. Insert $\int|p\rangle\langle p|\,\dd p = \mathbb 1$ and use $\langle x|p\rangle = e^{\mathrm ipx/\hbar}/\sqrt{2\pi\hbar}$ from the page on [position and momentum representations](../postulates-and-formalism/position-and-momentum-representations.md):

$$
K_0(x,t;x') = \frac{1}{2\pi\hbar}\int\exp\Big[\frac{\mathrm i}{\hbar}\Big(p\,d-\frac{p^2t}{2m}\Big)\Big]\dd p,\qquad d = x-x'
$$

Complete the square in the exponent:

$$
p\,d-\frac{p^2t}{2m} = \frac{md^2}{2t}-\frac{t}{2m}\Big(p-\frac{md}{t}\Big)^2
$$

The first term does not depend on $p$ and comes out of the integral. The rest is the Gaussian integral $\int e^{-\alpha q^2}\dd q = \sqrt{\pi/\alpha}$ with $\alpha = \mathrm it/2m\hbar$. It converges for $\mathrm{Re}\,\alpha>0$. For imaginary $\alpha$ we add a small positive real part and let it go to zero, which selects the root with $\sqrt{1/\mathrm i} = e^{-\mathrm i\pi/4}$. The result, for $t>0$, is

$$
K_0(x,t;x') = \sqrt{\frac{m}{2\pi\mathrm i\hbar t}}\;\exp\Big[\frac{\mathrm im(x-x')^2}{2\hbar t}\Big]
$$

**Reading the result.** A classical particle that covers $d$ in the time $t$ has speed $d/t$, and its kinetic energy times $t$ is $md^2/2t$. The phase is this quantity divided by $\hbar$, the first hint of the path integral.

The modulus $|K_0| = \sqrt{m/2\pi\hbar t}$ is the same at every $x$. A particle that starts at one exact point has a completely undetermined momentum, so it can arrive anywhere. The phase carries the information about motion: differentiating it with respect to $x$ gives the local wavenumber $m(x-x')/\hbar t$, that is the momentum $m(x-x')/t$ needed to arrive at $x$ at that time.

## Worked example: an electron packet

For an electron $\hbar/m = 1.158\times10^{-4}\unit{m^2/s}$. At $t = 10\unit{fs}$ the modulus is $|K_0| = 3.71\times10^8\unit{m^{-1}} = 0.371\unit{nm^{-1}}$. At a distance of $6\unit{nm}$ the local wavelength of $K_0$ is $ht/(m\,d) = 1.21\unit{nm}$, visible in the left panel of the figure.

Now let the initial state be the packet

$$
\psi(x,0) = (2\pi s^2)^{-1/4}\,e^{-x^2/4s^2}\,e^{\mathrm ip_0x/\hbar}
$$

with $s = 0.5\unit{nm}$ and $p_0^2/2m = 1\unit{eV}$, so that the speed is $v_0 = p_0/m = 5.93\times10^5\unit{m/s}$. The integral of $K_0$ with $\psi(x',0)$ is again Gaussian. Its squared modulus is a Gaussian density centred at $v_0t$ with standard deviation

$$
s(t) = s\,\sqrt{1+\Big(\frac{\hbar t}{2ms^2}\Big)^2}
$$

- At $t = 10\unit{fs}$ the centre is at $5.93\unit{nm}$. The ratio $\hbar t/2ms^2$ is $2.32$, so $s(t) = 1.26\unit{nm}$.
- At $t = 20\unit{fs}$ the centre is at $11.86\unit{nm}$ and $s(t) = 2.37\unit{nm}$.

A direct numerical integration with $K_0$ at $10\unit{fs}$ gives the same centre and width, and total probability $1$.

![Left: real part of the free propagator of an electron 10 fs after it starts at the origin; the modulus is constant and the oscillations become shorter with distance. Right: densities at 0, 10 and 20 fs of a packet with the momentum of a 1 eV electron, obtained by integrating the initial packet with the propagator](../../../figures/quantum-mechanics/path-integral/free-propagator-and-packet.svg)

## Checks

**Dimensions.** The quantity $m/\hbar t$ has units $\mathrm{kg/(J\,s^2)} = \mathrm{m^{-2}}$, so the prefactor is in $\mathrm{m^{-1}}$ and the phase is a pure number.

**Composition.** Multiply $K_0(x,t_2;y)$ by $K_0(y,t_1;x')$. As a function of $y$ the exponent is quadratic, and

$$
\frac{(x-y)^2}{t_2}+\frac{(y-x')^2}{t_1} = \frac{(x-x')^2}{t_1+t_2}+\frac{t_1+t_2}{t_1t_2}\,(y-y_0)^2,\qquad y_0 = \frac{t_1x+t_2x'}{t_1+t_2}
$$

The Gaussian integral over $y$ turns the two prefactors into the single one with $t_1+t_2$, as required. The point $y_0$ is where the uniform motion from $x'$ to $x$ is at the time $t_1$.

**Heavy particle.** For $m\to\infty$ at fixed $s$ and $v_0$, $s(t)\to s$, and the packet moves without spreading. For a proton in place of the electron, the width after $10\unit{fs}$ grows by less than one part in a million.

## Common mistakes

- **Treating $|K|^2\,\dd x$ as a normalized probability.** The state $|x'\rangle$ is not normalizable, and here $\int|K_0|^2\dd x$ diverges. Probabilities come from $|\psi|^2$, after the integration over the initial state.
- **Adding probabilities at the intermediate time.** The composition rule adds amplitudes. Replacing each $K$ by $|K|^2$ would describe a particle whose position is measured on the way.
- **Dropping the factor $\sqrt{1/\mathrm i}$.** The constant phase $-\pi/4$ is needed for the composition rule and for the limit $K_0\to\delta(x-x')$ as $t\to0$.
- **Confusing the propagator with the Green's function.** The retarded [Green's function](../../differential-equations/greens-functions/propagators.md) is $G = \theta(t)\,K/\mathrm i\hbar$, where the step function $\theta(t)$ is $1$ for $t>0$ and $0$ for $t<0$. It satisfies $(\mathrm i\hbar\,\partial_t-H)\,G = \delta(t)\,\delta(x-x')$; the linked page puts the same source in $(\partial_t+\mathrm iH/\hbar)\,G$ and so has $G = \theta(t)\,K$. By contrast, $K$ satisfies the equation without a source. Field theory often uses "propagator" for a Green's function.

## Limits and connections

The formulas assume a constant Hamiltonian. If $H$ depends on time, $U$ is no longer an exponential of $Ht$, and $K$ depends on the initial and final times separately. The composition rule survives. In a non-relativistic theory $K_0$ is non-zero at any distance after any time, however short. Speeds above that of light are not excluded, so the theory must not be used for them; the relativistic cure is described in [causality and microcausality](../../quantum-field-theory/canonical-quantization/causality-and-microcausality.md).

The composition rule can be applied again and again, cutting the time into many short steps. This leads to the next page, the *Feynman path integral*. Replacing $t$ by $-\mathrm i\hbar\beta$, with $\beta = 1/k_\text{B}T$, turns $U$ into $e^{-\beta H}$, and the integral $\int K(x,-\mathrm i\hbar\beta;x)\,\dd x$ into the canonical *partition function* at temperature $T$.

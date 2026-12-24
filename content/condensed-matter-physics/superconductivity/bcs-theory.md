---
id: condensed-matter-physics/superconductivity/bcs-theory
title: BCS theory
summary: Microscopic theory in which phonon-mediated attraction binds electrons into Cooper pairs, producing an energy gap.
prerequisites:
- condensed-matter-physics/superconductivity/superconductivity-phenomenology
- condensed-matter-physics/electrons-in-solids/free-fermi-gas
- condensed-matter-physics/lattice-dynamics/phonons
tags: [condensed-matter, superconductivity, cooper-pairs, energy-gap, isotope-effect]
aliases: [teoria BCS, coppie di Cooper, gap superconduttivo]
references:
  - title: BCS theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/BCS_theory
    license: CC-BY-SA-4.0
    note: Checked the authors and the 1957 date, the isotope effect with the inverse square root of the mass, and the specific-heat ratio of about 2.5 at the critical temperature.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A metal contains electrons that repel each other, and yet below a critical temperature these electrons enter a common state in which current flows without resistance. For more than forty years after the discovery of superconductivity nobody could say why. John Bardeen, Leon Cooper and Robert Schrieffer gave the answer in 1957. A weak attraction, carried by the vibrations of the lattice, joins electrons near the Fermi surface into pairs, and the pairs lock together into one state separated from its excitations by an energy gap.

## The idea in words

**Where attraction comes from.** An electron passing through the lattice pulls the positive ions towards its path. The ions are heavy and respond slowly. By the time they have moved, the electron is far away, and it leaves behind a region of slight positive charge that attracts a second electron. In quantum language the two electrons exchange a [phonon](../lattice-dynamics/phonons.md). Because the attraction acts after a delay, the electrons need not be close to each other at the same time, and their direct repulsion is much reduced.

**Why a weak attraction is enough.** Two particles alone in space, in three dimensions, bind only if their attraction exceeds a minimum strength. Electrons in a metal are different. The states below the Fermi energy are occupied, so the two electrons must use states at the edge of the Fermi sphere, where many states of nearly equal energy are available. With such a choice, any attraction binds them.

**Why there is a gap.** All pairs use the same states near the Fermi surface, and each pair profits from the presence of the others. Breaking one pair removes two electrons from this cooperation. That has a minimum cost, and at low temperature almost nothing in the metal can pay it.

![Left: energy needed to add one excitation (solid) against electron energy; it never falls below the gap, unlike in the normal metal (dotted). The probability that a pair state is filled (dashed) falls smoothly from one to zero. Right: gap (solid) and specific heat (dashed) against temperature; the specific heat jumps at the critical temperature to the normal line (dotted)](../../../figures/condensed-matter-physics/superconductivity/bcs-gap-and-spectrum.svg)

## Precise statement

Let $\xi_{\vec k} = \hbar^2k^2/2m_e-E_F$ be the energy of an electron measured from the Fermi energy. BCS theory simplifies the interaction to its essential part. Pairs of electrons in the states $\vec k\uparrow$ and $-\vec k\downarrow$ scatter into other such pairs with matrix element $-V_0/L^3$, with $V_0>0$ and $L^3$ the volume, if both energies satisfy $|\xi|<\hbar\omega_\text D$. Otherwise the element is zero. Here $\omega_\text D$ is the highest phonon frequency (the Debye frequency) and $V_0$ is in $\mathrm{J\,m^3}$.

Let $N_0 = \frac12g(E_F)$ be the density of states at the Fermi level for **one** spin direction. The product $N_0V_0$ is a pure number. When it is small, the theory gives:

$$
\Delta_0 = 2\hbar\omega_\text D\,e^{-1/N_0V_0},\qquad
k_\text{B}T_c = 1.134\,\hbar\omega_\text D\,e^{-1/N_0V_0},\qquad
E_{\vec k} = \sqrt{\xi_{\vec k}^2+\Delta^2}
$$

$\Delta$ is the **energy gap**, with value $\Delta_0$ at $T = 0$, and $E_{\vec k}$ is the energy of a single excitation. Creating excitations from the paired state always produces at least two, so the minimum cost is $2\Delta$. The unknown $V_0$ cancels in the ratio

$$
\frac{2\Delta_0}{k_\text{B}T_c} = 3.53
$$

## One pair: Cooper's problem

Place two extra electrons above a filled Fermi sphere that acts only by forbidding its states. Give them opposite momenta and opposite spins, with amplitude $a_{\vec k}$ for the pair $(\vec k,-\vec k)$. If $E$ is their energy relative to $2E_F$, the Schrödinger equation reads

$$
(2\xi_{\vec k}-E)\,a_{\vec k} = \frac{V_0}{L^3}\sum_{\vec k'}a_{\vec k'}
$$

The right side is a constant, $C$. So $a_{\vec k} = C/(2\xi_{\vec k}-E)$, and inserting this in the sum gives the condition

$$
1 = N_0V_0\int_0^{\hbar\omega_\text D}\frac{\dd\xi}{2\xi-E} = \frac{N_0V_0}2\ln\frac{2\hbar\omega_\text D-E}{-E}
$$

For small $N_0V_0$ the solution is $E = -2\hbar\omega_\text D\,e^{-2/N_0V_0}$. It is negative for any $V_0>0$: the filled sphere is unstable against the formation of such **Cooper pairs**. The function $e^{-2/N_0V_0}$ has no expansion in powers of $V_0$ around zero, which is why perturbation theory had failed to find it.

## All pairs together

Every electron near the surface may pair, so the sphere itself must be reconsidered. Describe each pair state $(\vec k\uparrow,-\vec k\downarrow)$ by an amplitude $v_{\vec k}$ of being filled and $u_{\vec k}$ of being empty, with $u^2+v^2 = 1$. This trial state is the central idea of the theory. Its mean energy, relative to $E_F$ per electron, is

$$
W = \sum_{\vec k}2\xi_{\vec k}v_{\vec k}^2-\frac{V_0}{L^3}\sum_{\vec k,\vec k'}u_{\vec k}v_{\vec k}\,u_{\vec k'}v_{\vec k'}
$$

The second term appears because moving a pair from $\vec k'$ to $\vec k$ requires $\vec k'$ filled and $\vec k$ empty before, and the reverse after. Set $v = \sin\phi$, $u = \cos\phi$, so that $uv = \frac12\sin2\phi$, and define $\Delta = (V_0/L^3)\sum_{\vec k}u_{\vec k}v_{\vec k}$. The condition $\partial W/\partial\phi_{\vec k} = 0$ is

$$
2\xi_{\vec k}\sin2\phi_{\vec k}-2\Delta\cos2\phi_{\vec k} = 0
$$

Hence $\tan2\phi = \Delta/\xi$, and the solution of lowest energy has

$$
v_{\vec k}^2 = \frac12\left(1-\frac{\xi_{\vec k}}{E_{\vec k}}\right),\qquad u_{\vec k}v_{\vec k} = \frac\Delta{2E_{\vec k}}
$$

Put the second result into the definition of $\Delta$ and divide by $\Delta$. This is the **gap equation**:

$$
1 = N_0V_0\int_0^{\hbar\omega_\text D}\frac{\dd\xi}{\sqrt{\xi^2+\Delta^2}} = N_0V_0\,\operatorname{arsinh}\frac{\hbar\omega_\text D}\Delta
$$

For small $N_0V_0$, $\operatorname{arsinh}x\approx\ln2x$, which gives $\Delta_0$.

**The gap.** Put one electron in $\vec k\uparrow$ and leave $-\vec k\downarrow$ empty. The pair state can no longer take part. Its contribution to $W$, which was $2\xi v^2-2\Delta uv = \xi-E_{\vec k}$, is lost, and the electron adds $\xi$. The change is $\xi-(\xi-E_{\vec k}) = E_{\vec k}\ge\Delta$.

**The energy gained.** Subtracting the energy of the filled sphere from $W$ and integrating gives, per unit volume,

$$
\frac{W_\text s-W_\text n}{L^3} = -\frac12N_0\Delta_0^2 = -\frac14g(E_F)\Delta_0^2
$$

This is the condensation energy, equal to $-B_c^2/2\mu_0$ on the [phenomenology page](superconductivity-phenomenology.md).

**Temperature.** At temperature $T$ each excitation is present with probability $f = 1/(e^{E/k_\text{B}T}+1)$. A pair state contributes $uv$ to the sum if it has no excitation, nothing if it has one, and $-uv$ if it has two. The average is $uv[(1-f)^2-f^2] = uv(1-2f)$, and $1-2f = \tanh(E/2k_\text{B}T)$. So

$$
1 = N_0V_0\int_0^{\hbar\omega_\text D}\frac{\tanh(E/2k_\text{B}T)}E\,\dd\xi
$$

As $T$ rises $\Delta$ must shrink. It vanishes at $T_c$, where $E = \xi$. For $\hbar\omega_\text D\gg k_\text{B}T_c$ the integral is then $\ln(1.134\,\hbar\omega_\text D/k_\text{B}T_c)$, which yields the formula for $T_c$. The constant $1.134$ is $2e^{\gamma}/\pi$, with $\gamma = 0.577$ Euler's constant.

## Worked example: aluminium

Aluminium has $T_c = 1.20\unit K$ and a Debye temperature $\hbar\omega_\text D/k_\text{B} = 428\unit K$. For its $1.81\times10^{29}$ conduction electrons per cubic metre, the free-electron formulas give $E_F = 11.7\unit{eV}$, $v_F = 2.03\times10^6\unit{m/s}$ and $g(E_F) = 2.33\times10^{28}\unit{eV^{-1}\,m^{-3}}$.

- **Coupling.** $N_0V_0 = 1/\ln(1.134\times428/1.20) = 0.167$. The factor $e^{-1/N_0V_0} = 0.0025$ explains why $T_c$ is so much lower than the phonon temperature.
- **Gap.** $\Delta_0 = 1.764\,k_\text{B}T_c = 0.182\unit{meV}$. Radiation can break pairs above the frequency $2\Delta_0/h = 88\unit{GHz}$, in the microwave range.
- **Critical field.** The condensation energy is $\frac14g(E_F)\Delta_0^2 = 1.94\times10^{20}\unit{eV/m^3} = 31\unit{J/m^3}$. Then $B_c = \sqrt{2\mu_0\times31} = 8.8\unit{mT}$. The measured value is about $10\unit{mT}$.
- **Size of a pair.** Pairing mixes states over an energy $\Delta_0$, hence over a range of wave numbers of order $\Delta_0/\hbar v_F$. The usual measure is $\hbar v_F/\pi\Delta_0 = 2.3\unit{\mu m}$, thousands of atomic distances. A cube of this side holds of order $N_0\Delta_0\times(2.3\unit{\mu m})^3\approx3\times10^7$ other pairs.

## Checks and predictions

**Dimensions.** $N_0$ is in $\mathrm{J^{-1}\,m^{-3}}$ and $V_0$ in $\mathrm{J\,m^3}$, so the exponent is a pure number.

**No attraction.** As $V_0\to0$, $\Delta_0\to0$ and $v^2$ becomes the sharp step of the [free Fermi gas](../electrons-in-solids/free-fermi-gas.md).

**Isotope effect.** Phonon frequencies scale with the ionic mass $M$ as $M^{-1/2}$. If nothing else changes, $T_c\propto M^{-1/2}$. Going from tin of mass $112$ to $124$ should lower $T_c$ by $5\%$, or about $0.2\unit K$.

**Specific heat.** Solving the gap equation at each $T$ gives the right panel of the figure. The specific heat jumps by $1.43$ times its normal value at $T_c$, and at low temperature it falls almost as $e^{-\Delta_0/k_\text{B}T}$. Near $T_c$ the gap closes as $3.06\,k_\text{B}T_c\sqrt{1-T/T_c}$.

## Common mistakes and limits

- **Picturing pairs as small molecules.** They overlap enormously, and they form and condense at the same temperature. The state is not a gas of tightly bound bosons.
- **Confusing the gap with that of a semiconductor.** It is tied to the Fermi level, not to the lattice, and it depends on temperature.
- **Explaining zero resistance by the gap alone.** An insulator has a gap too. What carries the current is the common state of the pairs, all moving with the same momentum.
- **Using $g(E_F)$ in place of $N_0$.** The factor $2$ sits in an exponent.
- **Trusting $3.53$ everywhere.** It holds for weak coupling. In lead and mercury, where electrons and phonons interact strongly, the ratio is larger. In *high-temperature superconductors* the gap depends on direction, and the origin of the attraction is still debated.

## Connections

The theory explains the facts collected in the [phenomenology of superconductivity](superconductivity-phenomenology.md). The sum $\sum uv$, which may also have a phase, is the microscopic origin of the order parameter of *Ginzburg-Landau theory*, and the charge $2e$ of a pair sets the flux quantum. That phase is the subject of the *Josephson effect*. Pairs with a different internal structure appear in *superfluid helium-3*.

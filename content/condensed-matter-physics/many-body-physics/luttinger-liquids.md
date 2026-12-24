---
id: condensed-matter-physics/many-body-physics/luttinger-liquids
title: Luttinger liquids
summary: One-dimensional interacting electron systems without quasiparticles, with spin-charge separation and power-law correlations.
prerequisites:
  - condensed-matter-physics/many-body-physics/fermi-liquid-theory
tags: [condensed-matter, many-body, one-dimensional-systems, spin-charge-separation, bosonization]
aliases: [liquido di Luttinger, liquido di Tomonaga-Luttinger]
references:
  - title: Luttinger liquid
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Luttinger_liquid
    license: CC-BY-SA-4.0
    note: Checked the history (Tomonaga 1950, Luttinger 1963, Mattis and Lieb 1965), the missing jump, the power laws, the pinching by impurities and the list of systems.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In three dimensions interacting electrons at low energy still look like particles, with a new mass: this is the content of [Fermi liquid theory](fermi-liquid-theory.md). In a thin wire, where electrons can move only along a line, this picture fails even if the interaction is weak. An electron added to the wire does not survive as a unit. Its charge and its spin travel away at different speeds. The state that replaces the Fermi liquid is called a **Luttinger liquid**.

## The idea in words

On a line an electron cannot step around its neighbour. To move, it must push the next one, which pushes the next. Individual motion turns into collective motion, as in a queue. The natural excitations are therefore waves of density, similar to sound.

With spin there are two kinds of wave. In a **charge** wave the densities of the two spin directions rise and fall together. In a **spin** wave one rises where the other falls, and the total density does not change. A repulsion resists compression, so it makes charge waves faster. It does not resist spin waves in the same way. Two different speeds mean that a localized electron, which is a pulse of both, comes apart.

Sin-Itiro Tomonaga found the description in terms of waves in 1950. Joaquin Luttinger proposed a solvable model in 1963, and Daniel Mattis and Elliott Lieb gave its correct solution in 1965.

## Why one dimension is special

The Fermi "surface" of a one-dimensional gas with $n$ electrons per unit length consists of two points, $\pm k_\text{F}$, with $k_\text{F} = \pi n/2$ when both spins are present. Near them the energy is linear, $\pm\hbar v_\text{F}(k\mp k_\text{F})$, with $v_\text{F}$ the Fermi velocity. We call electrons near $+k_\text{F}$ right movers and those near $-k_\text{F}$ left movers.

Take an electron from below $k_\text{F}$ and put it above, with momentum change $\hbar q$. In three dimensions the energy can be anything between zero and about $\hbar v_\text{F}q$, depending on the direction. In one dimension it is $\hbar v_\text{F}q$, whatever the starting point. All these pairs move together, and a packet of them does not spread: it behaves as a sound wave. The interaction then acts on many states of the same energy, and its effect is not a small correction to each.

## Precise statement

Two pairs of parameters describe the low-energy physics of a gapless one-dimensional system with spin: the velocities $v_\text{c}$ and $v_\text{s}$ of charge and spin waves, and two dimensionless numbers $K_\text{c}$ and $K_\text{s}$. The **Luttinger parameter** $K_\text{c}$ is $1$ without interaction, smaller than $1$ for repulsion and larger for attraction. If the interaction does not depend on the direction of the spin, $K_\text{s} = 1$ at low energy.

At a fixed number of right and left movers, every low-energy excitation is a set of charge and spin waves with energies $\hbar v_\text{c}|q|$ and $\hbar v_\text{s}|q|$. The occupation of the one-particle states at zero temperature has no jump. For repulsion close to $k_\text{F}$,

$$
n_k\simeq\frac12-A\,\mathrm{sgn}(k-k_\text{F})\,|k-k_\text{F}|^\alpha,\qquad
\alpha = \frac14\left(K_\text{c}+\frac1{K_\text{c}}-2\right)
$$

where $A$ is a positive constant and the formula holds for $\alpha<1$. The density of states for adding or removing one electron in the interior of the wire vanishes as $|E|^\alpha$ at the Fermi energy.

## Derivation

**Equations for the densities.** Let $R_\sigma(x,t)$ and $L_\sigma(x,t)$ be the densities of right and left movers of spin $\sigma$, measured from equilibrium. Suppose that only opposite spins interact, through a contact repulsion $g\,\delta(x)$, with $g$ an energy times a length. An electron of spin $\sigma$ then has the potential energy $g\,n_{-\sigma}$, with $n_\sigma = R_\sigma+L_\sigma$, and feels the force $-g\,\partial_xn_{-\sigma}$.

A force changes every wave number at the rate force$/\hbar$. States are spaced so that there is one per $2\pi$ of $k$ and unit length. The number of right movers therefore grows at the rate force$/2\pi\hbar$, and that of left movers falls at the same rate:

$$
(\partial_t+v_\text{F}\partial_x)R_\sigma = -\frac g{2\pi\hbar}\,\partial_xn_{-\sigma},\qquad
(\partial_t-v_\text{F}\partial_x)L_\sigma = +\frac g{2\pi\hbar}\,\partial_xn_{-\sigma}
$$

With $j_\sigma = R_\sigma-L_\sigma$, the sum and the difference are

$$
\partial_tn_\sigma = -v_\text{F}\,\partial_xj_\sigma,\qquad
\partial_tj_\sigma = -v_\text{F}\,\partial_xn_\sigma-\frac g{\pi\hbar}\,\partial_xn_{-\sigma}
$$

**Separation.** Add and subtract the two spins: $n_\text{c} = n_\uparrow+n_\downarrow$ and $n_\text{s} = n_\uparrow-n_\downarrow$. Eliminating $j$, each satisfies its own [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md),

$$
\partial_t^2n_\text{c} = v_\text{c}^2\,\partial_x^2n_\text{c},\qquad
\partial_t^2n_\text{s} = v_\text{s}^2\,\partial_x^2n_\text{s},\qquad
v_\text{c,s} = v_\text{F}\sqrt{1\pm\frac g{\pi\hbar v_\text{F}}}
$$

with the plus sign for charge. The parameter is $K_\text{c} = v_\text{F}/v_\text{c}$. We have neglected the curvature of the energy and, for the spin, collisions in which two electrons of opposite spin exchange sides. For repulsion the latter lose importance at low energy and lead to $K_\text{s} = 1$. The formula for $v_\text{s}$ is then reliable to first order in $g$.

**The electron comes apart.** Add one right mover: a pulse with $n_\text{c} = j_\text{c}$. Split it into waves moving right and left at $v_\text{c}$, with amplitudes $a$ and $b$. Then $a+b = 1$, and the first equation requires $v_\text{F} = v_\text{c}(a-b)$. Hence $a = (1+K_\text{c})/2$ and $b = (1-K_\text{c})/2$. Even the charge splits, into two parts that are not whole electrons.

**The exponent.** Put the system in a ring of length $L$. A right-moving density wave with $q = 2\pi\nu/L$, where $\nu = 1,2,\dots$, is a harmonic oscillator. The density operator can lift any of the $\nu$ top electrons to an empty state, so its amplitude per quantum is $\sqrt\nu$. Adding an electron at a point changes each Fourier component of the density by $1$, hence displaces each oscillator by $1/\sqrt\nu$. This displacement is divided equally, in square, between charge and spin.

Interactions mix right and left charge waves. In terms of the true waves the displacement of the charge oscillators is $\cosh\vartheta/\sqrt{2\nu}$ for right and $\sinh\vartheta/\sqrt{2\nu}$ for left, up to sign, with $e^{-2\vartheta} = K_\text{c}$. The probability that a displaced oscillator is still in its ground state is $e^{-(\text{displacement})^2}$. Relative to the case without interaction, the probability that the added electron excites no wave is therefore

$$
Z = \prod_{\nu=1}^{M}\exp\left[-\frac{\cosh^2\vartheta+\sinh^2\vartheta-1}{2\nu}\right] = \exp\left[-\sinh^2\vartheta\sum_{\nu=1}^{M}\frac1\nu\right]\sim M^{-\alpha},\qquad\alpha = \sinh^2\vartheta
$$

Here $M$ is of the order of the number of electrons, and $4\sinh^2\vartheta = K_\text{c}+1/K_\text{c}-2$. The quasiparticle weight $Z$ is zero in an infinite system. At a distance $|k-k_\text{F}|$ from the Fermi point the relevant length is $1/|k-k_\text{F}|$, and the jump is replaced by $|k-k_\text{F}|^\alpha$.

## Worked example: a gas of cold atoms

Lithium-6 atoms in two internal states act as spin-$\tfrac12$ fermions with contact repulsion. In narrow tubes of light they form one-dimensional gases, and the two speeds have been measured separately. Take $k_\text{F} = 7.35\unit{\mu m^{-1}}$, the value for the fullest tubes in one such experiment. Then $n = 4.68\unit{\mu m^{-1}}$ and $v_\text{F} = \hbar k_\text{F}/m = 77.6\unit{mm/s}$, with $m$ the mass of the atom.

The strength of the interaction is measured by $\gamma = mg/\hbar^2n$. Since $v_\text{F} = \pi\hbar n/2m$, $g/\pi\hbar v_\text{F} = 2\gamma/\pi^2$. This model can be solved exactly by a method called the Bethe ansatz. For $\gamma = 5$, a strong repulsion chosen as an illustration, it gives

$$
v_\text{c} = 1.387\,v_\text{F} = 108\unit{mm/s},\qquad v_\text{s} = 0.626\,v_\text{F} = 48.6\unit{mm/s}
$$

The simple formula predicts $1.419\,v_\text{F}$ for the charge, $2\,\%$ too much. For the spin it fails, because $2\gamma/\pi^2>1$. After $1\unit{ms}$ the two pulses are $59\unit{\mu m}$ apart.

From $K_\text{c} = 1/1.387 = 0.721$, a fraction $(1-K_\text{c})/2 = 14\,\%$ of the charge goes backwards. The exponent is $\alpha = 0.027$. For $M = 50$ atoms $Z\sim50^{-0.027} = 0.90$. The quasiparticle dies, but very slowly.

![Left: exact velocities of charge waves, solid, and spin waves, dashed, against the interaction strength γ, compared with the density-wave formula, dotted, which is good for weak interaction. Right: charge, solid, and spin, dashed, of an added electron at three times for γ = 5. The spin lags behind, and 14 % of the charge moves to the left](../../../figures/condensed-matter-physics/many-body-physics/luttinger-spin-charge.svg)

## Checks

**Dimensions.** $g/\hbar v_\text{F}$ is (energy × length)/(energy × length), a number.

**No interaction.** For $g = 0$, $v_\text{c} = v_\text{s} = v_\text{F}$ and $\alpha = 0$: the pulse stays together and the jump returns.

**Weak interaction.** At $\gamma = 0.355$ the exact values are $1.035$ and $0.965$, and the formula gives $1.035$ and $0.963$.

**Infinite repulsion.** Atoms of opposite spin then avoid each other as strictly as equal ones. The density behaves as that of a gas without spin, whose Fermi wave number is $2k_\text{F}$. So $v_\text{c}\to2v_\text{F}$, $K_\text{c}\to\tfrac12$ and $\alpha\to\tfrac18$. The exact solution at $\gamma = 627$ gives $1.991$. The spin velocity tends to zero, since exchanging neighbours becomes impossible.

## Common mistakes

- **Imagining that an electron breaks into two smaller particles.** Charge and spin are collective waves of the whole liquid. Outside the wire electrons are whole.
- **Expecting a gap.** The density of states vanishes at one energy, as a power law, but waves of arbitrarily low energy exist and a clean wire conducts.
- **Saying that there is no trace of the Fermi points.** $n_k$ still has a singularity at $k_\text{F}$, with infinite slope for $\alpha<1$, and correlations oscillate with $2k_\text{F}$.
- **Applying the theory at any energy.** It needs energies far below the Fermi energy, where the curvature is negligible, and temperatures at which motion across the wire is frozen.

## Limits and connections

Some systems leave this class. An attraction can open a gap for spin waves. In a half-filled lattice repulsion opens a gap for charge, and the wire becomes a *Mott insulator*. Weak coupling between parallel wires can restore a Fermi liquid or an ordered state at low temperature.

For repulsive electrons even one weak impurity matters: at low temperature it effectively cuts the wire, and the conductance falls to zero as a power of $T$. Besides cold atoms, carbon nanotubes, semiconductor wires, chains of spins and the edges of *fractional quantum Hall* systems are described in this language. Rewriting fermions in one dimension as waves is called *bosonization*.

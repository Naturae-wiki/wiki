---
id: nuclear-physics/nuclear-models/nuclear-shell-model
title: Nuclear shell model
summary: Nucleons move in a mean-field potential with spin-orbit coupling, filling energy shells.
prerequisites:
  - nuclear-physics/nuclear-properties/nuclear-spin
tags: [nuclear-physics, shell-model, spin-orbit, mean-field, woods-saxon]
aliases: [modello a shell nucleare, modello a gusci]
references:
  - title: Nuclear shell model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_shell_model
    license: CC-BY-SA-4.0
    note: Checked the oscillator totals 2, 8, 20, 40, 70, 112, the effect of a flat-bottomed well and of the spin-orbit term, the intruder levels, the 1949 and 1963 dates, and the limits of the model.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Electrons in an atom fill shells around a heavy centre. A nucleus has no centre: its protons and neutrons are held only by one another. Yet measured properties of nuclei show clear signs of shells, with sudden changes after certain numbers of protons or neutrons. The **nuclear shell model** explains them by assuming that each nucleon moves almost independently in an average potential created by all the others. The potential must include one ingredient that atoms have only as a small correction: a strong coupling between the spin of a nucleon and its orbital motion.

## The idea in words

Follow one neutron through a large nucleus. It feels the short-range attraction of whichever nucleons happen to be near. Inside, neighbours surround it on all sides, so the pulls cancel on average and it moves freely. Near the surface more nucleons lie behind it than in front, and it is pulled back. The average effect is a potential well with a flat bottom and a soft edge.

It may seem strange that nucleons, packed closely together, can travel without colliding. The reason is the *Pauli exclusion principle*, by which no two identical nucleons can occupy the same quantum state. In the ground state all low levels are full. A collision would have to move nucleons into states that are free, and there is not enough energy for that. The collisions are blocked, and the orbits survive.

The levels of the well come in groups separated by gaps. A nucleus whose last nucleon just fills a group is especially stable, and the next nucleon is held more loosely.

## Precise statement

Each nucleon of mass $m$ has the single-particle Hamiltonian

$$
H = \frac{\vec p^{\,2}}{2m}+V(r)+V_{ls}(r)\,\frac{\vec\ell\cdot\vec s}{\hbar^2},
$$

where $\vec p$ is the momentum, $r$ the distance from the centre, $\vec\ell$ and $\vec s$ the orbital and spin angular momentum and $\hbar$ the reduced Planck constant. Protons have the Coulomb potential in addition. A realistic central part is the **Woods-Saxon** potential

$$
V(r) = -\frac{V_0}{1+\mathrm e^{(r-R)/a}},
$$

with depth $V_0\approx50\unit{MeV}$, radius $R\approx1.25A^{1/3}\unit{fm}$ for mass number $A$, and surface thickness parameter $a\approx0.6\unit{fm}$. The spin-orbit function $V_{ls}(r)$, also an energy, is proportional to $\frac1r\frac{\dd V}{\dd r}$ with the factor chosen so that it is *negative*. It acts mainly at the surface, where the density changes.

A level is labelled $n\ell_j$. Here $n = 1, 2, \dots$ counts the levels of the same $\ell$ from the lowest; $\ell = 0,1,2,3,4,5,6$ is written s, p, d, f, g, h, i; and $j = \ell\pm\tfrac12$ is the total angular momentum of the nucleon. Each level holds $2j+1$ protons or $2j+1$ neutrons, filled separately.

## Step 1: the harmonic oscillator

The simplest well with bound levels is $V = \tfrac12m\omega^2r^2$, with $\omega$ its angular frequency. It is the sum of three independent oscillators along $x$, $y$ and $z$, each with energy $(n_i+\tfrac12)\hbar\omega$, where $n_i = 0,1,2,\dots$ Therefore

$$
E_N = \left(N+\tfrac32\right)\hbar\omega,\qquad N = n_x+n_y+n_z .
$$

For given $N$ and $n_x$, the number $n_y$ can take $N-n_x+1$ values. Summing over $n_x$ from $0$ to $N$ gives $(N+1)(N+2)/2$ states, and two spin directions double this to $(N+1)(N+2)$. The capacities are $2, 6, 12, 20, 30, 42$ and the running totals

$$
\sum_{k=0}^{N}(k+1)(k+2) = \tfrac13(N+1)(N+2)(N+3) = 2,\ 8,\ 20,\ 40,\ 70,\ 112 .
$$

The observed closed shells are $2, 8, 20, 28, 50, 82, 126$. The first three agree. The others do not.

**The size of $\hbar\omega$.** In a harmonic oscillator half of the energy is potential energy. Fill the levels with $A/2$ protons and $A/2$ neutrons up to a large $N$, and set $K = N+2$. Keeping the leading powers of $K$, the running total gives $A/2\approx K^3/3$, and the sum of the energies is $2\times\tfrac14K^4\hbar\omega$. The potential half equals $\tfrac12m\omega^2A\langle r^2\rangle$, with $\langle r^2\rangle = \tfrac35r_0^2A^{2/3}$ for a uniform sphere of radius $r_0A^{1/3}$. Eliminating $K$,

$$
\hbar\omega = \frac54\left(\frac32\right)^{1/3}\frac{\hbar^2}{mr_0^2}A^{-1/3}\approx41\,A^{-1/3}\unit{MeV}\quad(r_0 = 1.2\unit{fm}).
$$

## Step 2: a well with a flat bottom

The oscillator potential keeps rising, whereas the real one is flatter inside. Compared with an oscillator, a flatter well lowers states with large $\ell$, whose probability is concentrated towards the edge. The degenerate shells split: in the shell $N = 4$ the order becomes 1g, 2d, 3s. A smooth central well of realistic shape, however, does not put the large gaps after $28$, $50$, $82$ and $126$.

## Step 3: spin-orbit coupling

Square $\vec j = \vec\ell+\vec s$ to obtain

$$
\frac{\langle\vec\ell\cdot\vec s\rangle}{\hbar^2} = \tfrac12\left[j(j+1)-\ell(\ell+1)-\tfrac34\right] = \begin{cases}+\tfrac12\ell & j = \ell+\tfrac12\\ -\tfrac12(\ell+1) & j = \ell-\tfrac12.\end{cases}
$$

Since $V_{ls}<0$, the state with spin parallel to the orbital motion is lowered and the other is raised. Their separation is $|\langle V_{ls}\rangle|\,(2\ell+1)/2$, where $\langle V_{ls}\rangle$ is the average over the orbit. It grows with $\ell$, so the effect is greatest for the level with the largest $\ell$ in each oscillator shell. Its lower member, with $j = \ell+\tfrac12$, drops into the shell below, or into the gap beneath, and is called an **intruder**:

- 1f$_{7/2}$ holds 8 and closes a shell at $20+8 = 28$;
- 1g$_{9/2}$ holds 10 and joins the shell below it: $40+10 = 50$;
- 1h$_{11/2}$ holds 12: $70+12 = 82$;
- 1i$_{13/2}$ holds 14: $112+14 = 126$.

These are the observed numbers. The intruder has opposite parity from its new companions, because parity is $(-1)^\ell$ and $\ell$ differs by an odd number.

![Neutron levels computed for lead-208. Left, dotted: oscillator shells with their running totals. Centre: Woods-Saxon well, where each shell splits by orbital angular momentum. Right: the same well with spin-orbit coupling and the running number of neutrons. Wide gaps open after 82 and 126](../../../figures/nuclear-physics/nuclear-models/neutron-levels-in-lead-208.svg)

## Worked example: neutrons in lead-208

The figure comes from a numerical solution of the radial Schrödinger equation with a standard set of parameters: $V_0 = 44.0\unit{MeV}$ for neutrons in this nucleus, $R = 7.52\unit{fm}$ and $a = 0.67\unit{fm}$.

**Oscillator scale.** $\hbar\omega = 41/208^{1/3} = 6.9\unit{MeV}$, the spacing in the left column.

**A splitting.** With $\ell = 6$, the two 1i levels are computed at $-8.33\unit{MeV}$ ($j = \tfrac{13}2$) and $-2.93\unit{MeV}$ ($j = \tfrac{11}2$). They are $5.4\unit{MeV}$ apart, nearly as much as an oscillator shell. For 1p, with $\ell = 1$, the splitting is only $0.4\unit{MeV}$.

**The gap at 126.** The last filled level is 3p$_{1/2}$ at $-7.19\unit{MeV}$, and the first empty one is 2g$_{9/2}$ at $-3.60\unit{MeV}$. In this picture the energy needed to remove a neutron from lead-208 is $7.2\unit{MeV}$, and from lead-209 $3.6\unit{MeV}$. Atomic masses give $7.37$ and $3.94\unit{MeV}$. The observed spins agree too: lead-207, with one neutron missing, has $\tfrac12^-$, and lead-209 has $\tfrac92^+$.

## Checks

**Counting.** The capacities $2j+1$ of the two partners add up to $(2\ell+2)+2\ell = 2(2\ell+1)$, the capacity without spin-orbit coupling.

**Centre of gravity.** Weighted by these capacities, the two values of $\vec\ell\cdot\vec s$ cancel: $(2\ell+2)\tfrac\ell2-2\ell\,\tfrac{\ell+1}2 = 0$. The coupling splits a level without shifting its average, to first order.

**No coupling.** If $V_{ls}\to0$, the right column of the figure returns to the central one. For $\ell = 0$ there is nothing to split.

**Dimensions.** $\hbar^2/(mr_0^2)$ is an energy: $41.5\unit{MeV\,fm^2}/1.44\unit{fm^2} = 28.8\unit{MeV}$.

## Common mistakes and limits

- **Borrowing the sign from atoms.** In atoms the state with smaller $j$ lies lower; in nuclei it is the one with larger $j$. The nuclear effect comes from the strong interaction, not from magnetism, and is much larger.
- **Reading $n$ as in hydrogen.** In nuclear notation $n$ counts levels of one $\ell$, so 1d and 1f exist.
- **Treating the order of levels as universal.** It shifts with $A$ and differs between protons and neutrons. In the figure 2s$_{1/2}$ lies above 1d$_{3/2}$, while in light nuclei the order is reversed.
- **Stopping at independent particles.** The mean field leaves out a *residual interaction* between nucleons. Pairing is part of it, and nuclei with several nucleons outside closed shells need calculations that mix many configurations.
- **Applying a spherical well everywhere.** Far from closed shells many nuclei are deformed, and the levels must be recomputed in a deformed potential.

## Connections

Maria Goeppert Mayer and J. Hans D. Jensen independently arrived at the strong spin-orbit coupling in 1949, and shared the 1963 Nobel Prize in Physics with Eugene Wigner. The model justifies the ground-state rules of [nuclear spin](../nuclear-properties/nuclear-spin.md) and uses the radius from [nuclear size](../nuclear-properties/nuclear-size.md). *Magic numbers* examines the experimental evidence for the gaps. *Nuclear electromagnetic moments* tests the orbit of the last nucleon. The *Collective model* joins these orbits to the motion of the nucleus as a whole, and *Deformed nuclei* follows them in a well that is not spherical.

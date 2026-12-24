---
id: computational-physics/computational-methods/molecular-dynamics
title: Molecular dynamics
summary: Simulation of many interacting particles by integrating Newton's equations with model force fields.
prerequisites: [numerical-analysis/differential-equations/symplectic-integrators]
tags: [computational-physics, molecular-dynamics, lennard-jones, simulation]
aliases: [dinamica molecolare]
references:
  - title: Molecular dynamics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Molecular_dynamics
    license: CC-BY-SA-4.0
    note: History (Alder and Wainwright, Rahman), femtosecond time steps, periodic boundaries, cutoffs and Ewald sums, ensembles and thermostats, cost scaling.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Molecular dynamics (MD) is the most literal way to compute what matter does: put a few hundred to a few million atoms in a box, give each one a position and a velocity, calculate the force each feels from the others, and let Newton's second law move them forward a tiny step at a time. After many steps the atoms have explored the arrangements typical of a liquid, a solid or a protein in water, and averages over the trajectory give temperature, pressure, structure, diffusion and other measurable properties. The picture to keep in mind is a film of the atoms, made frame by frame, from which one measures things as an experimenter would. Two choices decide whether the film is faithful: the model of the forces, and the integrator that turns forces into motion. The integrator is the subject of the page on [symplectic integrators](../../numerical-analysis/differential-equations/symplectic-integrators.md); this page puts it to work.

## The equations being solved

For $N$ atoms with masses $m_i$ and positions $\vec r_i$, the motion follows from a potential energy $U(\vec r_1,\dots,\vec r_N)$, the *force field*:

$$
m_i\,\ddot{\vec r}_i=\vec F_i=-\nabla_iU,\qquad i=1,\dots,N .
$$

The simplest force field is a sum over pairs, $U=\sum_{i<j}V(r_{ij})$ with $r_{ij}=|\vec r_i-\vec r_j|$. For noble gases the standard choice is the **Lennard-Jones potential**

$$
V(r)=4\varepsilon\left[\left(\frac{\sigma}{r}\right)^{12}-\left(\frac{\sigma}{r}\right)^{6}\right],
$$

where $\varepsilon$ (in $\mathrm{J}$) is the depth of the well and $\sigma$ (in $\mathrm{m}$) the distance at which $V=0$. The $r^{-6}$ term is the van der Waals attraction between induced dipoles; the $r^{-12}$ term is a convenient model of the steep repulsion when electron clouds overlap. Setting $V'(r)=0$ gives the minimum at $r=2^{1/6}\sigma\approx1.12\sigma$, where $V=-\varepsilon$. Force fields for molecules add terms for bonds, angles, torsions and electrostatic charges, but the method is the same.

Measured quantities come from averages over the trajectory. With $K=\sum_i\tfrac12m_iv_i^2$ and total momentum fixed at zero, the temperature is defined by equipartition as $k_\text{B}T=2K/(3N-3)$, the three removed degrees of freedom being the centre-of-mass motion. The pressure in a box of volume $V$ follows from the virial theorem,

$$
P=\frac{Nk_\text{B}T}{V}+\frac{1}{3V}\Big\langle\sum_{i<j}\vec r_{ij}\cdot\vec F_{ij}\Big\rangle ,
$$

the ideal-gas term plus the contribution of the forces between pairs.

## How a simulation is built

**Integrator.** The standard choice is velocity Verlet: a half kick $\vec v\leftarrow\vec v+\tfrac12\Delta t\,\vec F/m$, a drift $\vec r\leftarrow\vec r+\Delta t\,\vec v$, a new force evaluation, and a second half kick. It needs one force evaluation per step, the expensive part, and it is time-reversible and symplectic, so the energy error stays bounded instead of drifting. High-order schemes such as fourth-order Runge-Kutta are worse here: they need four force evaluations per step and let the energy drift.

**Periodic boundaries.** A box of a thousand atoms has a large fraction of them at its walls. To imitate bulk matter, the box is surrounded by copies of itself: an atom leaving through one face re-enters through the opposite one, and each atom interacts with the nearest image of every other (the minimum-image convention). The box must be larger than twice the range of the forces, and longer-wavelength fluctuations than the box size are absent.

**Cutoffs and neighbour lists.** Summing over all pairs costs a time proportional to $N^2$. Short-range forces are cut off at a distance $r_\text{c}$, typically $2.5\sigma$ for Lennard-Jones, and the potential is shifted so it reaches zero there, avoiding jumps in energy. Lists of neighbours within slightly more than $r_\text{c}$, rebuilt every few steps, bring the cost down to proportional to $N$. Electrostatic forces fall off too slowly to cut; they are handled by Ewald-type sums that split them into a short-range part and a smooth long-range part computed with fast Fourier transforms.

**Time step.** The step must resolve the fastest motion in the system. In molecules this is the vibration of bonds to hydrogen, with periods near $10\unit{fs}$, so steps of about $1\unit{fs}$ are usual; constraining those bonds to fixed length allows roughly double that.

**Ensemble.** Plain Newtonian dynamics conserves energy, so it samples the microcanonical ensemble. To simulate at fixed temperature, a thermostat adds a gentle coupling to a heat bath, for example through the Nosé-Hoover equations or Langevin friction and noise. Treating time averages as ensemble averages assumes that the trajectory explores the accessible states fairly, the ergodic hypothesis.

## Worked example: a small sample of liquid argon

Reduced units make the numbers universal: lengths in $\sigma$, energies in $\varepsilon$, masses in $m$, and time in $\tau=\sigma\sqrt{m/\varepsilon}$. For argon the usual parameters, those used by Rahman in the early simulations of liquid argon, are $\varepsilon/k_\text{B}=120\unit{K}$ and $\sigma=0.34\unit{nm}$, with $m=39.95\unit{u}=6.63\times10^{-26}\unit{kg}$. Then $\varepsilon=120\times1.381\times10^{-23}=1.66\times10^{-21}\unit{J}$ and

$$
\tau=0.34\times10^{-9}\unit{m}\times\sqrt{\frac{6.63\times10^{-26}\unit{kg}}{1.66\times10^{-21}\unit{J}}}\approx2.2\times10^{-12}\unit{s}.
$$

Dimensional check: $\sqrt{\mathrm{kg/J}}=\mathrm{s/m}$, so $\tau$ is a time. A step $\Delta t=0.005\tau$ is about $11\unit{fs}$, longer than in molecules because argon has no stiff bonds.

The figure comes from a run with $N=108$ atoms at reduced density $N\sigma^3/V=0.8$, which for argon is $0.8\times6.63\times10^{-26}/(0.34\times10^{-9})^3\approx1.35\times10^3\unit{kg/m^3}$, close to liquid argon. The box is $5.13\sigma\approx1.7\unit{nm}$ wide. The atoms start on a face-centred cubic lattice with random velocities giving $k_\text{B}T=1.5\varepsilon$. Within about $0.2\tau$ the lattice melts: potential energy per atom rises from $-5.9\varepsilon$ to about $-4.9\varepsilon$, and the kinetic energy falls by the same amount, settling at a temperature near $0.80\,\varepsilon/k_\text{B}$, about $96\unit{K}$. The total energy is $-3.695\varepsilon$ per atom with fluctuations of $2\times10^{-4}\varepsilon$ for $\Delta t=0.005\tau$. With a step four times longer they are about $6\times10^{-3}\varepsilon$, some thirty times larger, still bounded but a warning that the step is near its limit. The whole run, $10\tau\approx22\unit{ps}$, takes a few seconds on a laptop.

![Energy per atom in a 108-atom Lennard-Jones simulation with velocity Verlet: kinetic (dashed) and potential (solid blue) energy exchange as the starting crystal melts, while the total energy stays flat for time step $0.005\tau$ (solid black) and $0.02\tau$ (dotted, shifted up by $1.5\varepsilon$)](../../../figures/computational-physics/computational-methods/lj-energy-conservation.svg)

## Checks

- **Energy conservation.** In a run without a thermostat the total energy must stay constant within small, bounded fluctuations; a steady drift points to a step too long, a cutoff without a shift, or a bug in the forces.
- **Momentum.** With pairwise forces obeying Newton's third law, the total momentum stays at its initial value, zero, to rounding error.
- **Forces against energies.** Comparing $\vec F_i$ with a finite-difference derivative of $U$ catches sign and factor errors.
- **Limits.** At low density the pressure tends to $Nk_\text{B}T/V$; in a cold crystal the atoms vibrate about their lattice sites with the frequencies of a harmonic solid.

## Common mistakes and limits

- **Reading the start as equilibrium.** The first part of a run, here the melting, is not representative; averages are taken only after the system has settled.
- **Too long a time step.** The energy first fluctuates more, then drifts and finally blows up. The safe step is set by the fastest vibration, not by the slowest process of interest.
- **Confusing temperature and kinetic energy at the start.** Setting the initial velocities to temperature $T$ does not mean the system stays there: kinetic energy flows into potential energy until equipartition holds.
- **Expecting quantum effects.** MD moves nuclei classically. Light atoms at low temperature, such as hydrogen, need quantum corrections, and chemical reactions need force fields or methods that allow bonds to break.
- **Overreaching in time.** Even large simulations cover nanoseconds to microseconds. Slow processes such as protein folding or nucleation are rare events that need special sampling methods.
- **Trusting the force field blindly.** The results are only as good as $U$; a model fitted to one phase or temperature can fail at another.

## Connections

The integrator comes from [symplectic integrators](../../numerical-analysis/differential-equations/symplectic-integrators.md). The temperature definition rests on the [equipartition of energy](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md). [Monte Carlo methods](../../numerical-analysis/core-algorithms/monte-carlo-methods.md) sample the same ensembles without following real dynamics, and so give static properties but not transport. Later pages use MD for *radial distribution functions*, *diffusion and transport coefficients* and *ab initio molecular dynamics*, in which the forces come from electronic-structure calculations instead of a fitted model.

---
id: condensed-matter-physics/electrons-in-solids/effective-mass
title: Effective mass
summary: The parameter that makes an electron near a band extremum respond to forces as a free particle with a modified mass.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/blochs-theorem
tags: [condensed-matter, energy-bands, band-curvature, semiconductors, electron-dynamics]
aliases: [massa efficace, tensore di massa efficace]
references:
  - title: Effective mass (solid-state physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Effective_mass_(solid-state_physics)
    license: CC-BY-SA-4.0
    note: Checked the tensor definition, the 0.067 of GaAs, the 1.06 density-of-states mass of silicon at 4 K, its six valleys, the two kinds of average, and cyclotron resonance.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An electron in gallium arsenide accelerates in an electric field as if it were fifteen times lighter than an electron in vacuum. Nothing has happened to the electron itself. It is moving through a crystal, and the ions push and pull on it at every moment. The effective mass is a way of hiding all these internal forces in one number, so that we can apply Newton's second law using only the force we control. It is the reason why semiconductor physics can often be done with formulas for free particles.

## The idea in words

[Bloch's theorem](blochs-theorem.md) says that an electron in a perfect crystal has a wave vector $\vec k$, an energy $E(\vec k)$ and a velocity given by the slope of $E(\vec k)$. An external force changes $\vec k$ steadily. How much the velocity changes depends on how quickly the slope varies with $\vec k$, that is, on the curvature of the band.

Near the bottom of a band the energy curve is a parabola, just as for a free particle, but with its own curvature. A sharply curved band gives a large change of velocity for a given force: the electron seems light. A flat band gives a small change: it seems heavy. Near the top of a band the curvature is negative, and pushing the electron forward slows it down.

![Left: a band with the parabolas that touch it at its minimum, dashed, and at its maxima, dotted. Right: velocity, dashed, and inverse effective mass, solid, along the same band, in units of their largest values. The velocity is greatest where the inverse mass vanishes, and falls where the mass is negative](../../../figures/condensed-matter-physics/electrons-in-solids/band-curvature-and-mass.svg)

## Precise statement

For a band $E(\vec k)$, in joules, the **inverse effective mass tensor** is

$$
\left(\frac1{m^*}\right)_{ij}=\frac1{\hbar^2}\,\frac{\partial^2E}{\partial k_i\,\partial k_j},\qquad i,j=x,y,z .
$$

Its units are $\mathrm{kg^{-1}}$. It is symmetric, so it can be made diagonal by choosing suitable axes. An electron in this band, subject to a weak and slowly varying external force $\vec F$, has the acceleration

$$
\frac{\dd v_i}{\dd t}=\sum_j\left(\frac1{m^*}\right)_{ij}F_j .
$$

Near a minimum or maximum at $\vec k_0$, along the principal axes,

$$
E(\vec k)\approx E(\vec k_0)+\sum_i\frac{\hbar^2(k_i-k_{0i})^2}{2m_i} ,
$$

where the constants $m_i$ are the **effective masses**. They are positive at a minimum and negative at a maximum. If the three are equal there is a single mass $m^*$, usually quoted as a multiple of the free mass $m_e$.

## Derivation of the equation of motion

**The wave vector grows in proportion to the force.** Let $H$ be the Hamiltonian of the crystal, and add a uniform force: $H'=H-\vec F\cdot\vec r$. Let $T_{\vec R}$ be the shift by a lattice vector, $T_{\vec R}\psi(\vec r)=\psi(\vec r+\vec R)$. It leaves $H$ unchanged but turns $-\vec F\cdot\vec r$ into $-\vec F\cdot\vec r-\vec F\cdot\vec R$. Therefore $T_{\vec R}H'=(H'-\vec F\cdot\vec R)\,T_{\vec R}$. The state at time $t$ is $\psi(t)=e^{-\mathrm iH't/\hbar}\psi(0)$. If $\psi(0)$ is a Bloch state with wave vector $\vec k$,

$$
T_{\vec R}\,\psi(t)=e^{-\mathrm i(H'-\vec F\cdot\vec R)t/\hbar}\,T_{\vec R}\,\psi(0)=e^{\mathrm i(\vec k+\vec Ft/\hbar)\cdot\vec R}\,\psi(t) .
$$

So $\psi(t)$ still has the Bloch form, with wave vector $\vec k+\vec Ft/\hbar$. In other words

$$
\hbar\frac{\dd\vec k}{\dd t}=\vec F .
$$

This is exact for a uniform force. Only the external force appears. If the force is also weak, the electron stays in the same band.

**The velocity.** On the Bloch page we found $\vec v=\frac1\hbar\nabla_{\vec k}E$. Differentiating with the chain rule,

$$
\frac{\dd v_i}{\dd t}=\frac1\hbar\sum_j\frac{\partial^2E}{\partial k_i\partial k_j}\frac{\dd k_j}{\dd t}=\frac1{\hbar^2}\sum_j\frac{\partial^2E}{\partial k_i\partial k_j}F_j ,
$$

which is the stated law.

## What determines the mass

The equation for the periodic part $u_{\vec k}$ of the Bloch function contains $\frac1{2m_e}(\vec p+\hbar\vec k)^2$ with $\vec p=-\mathrm i\hbar\nabla$. For an extremum at $\vec k=0$, expand the square. The terms with $\vec k$ are $\frac\hbar{m_e}\vec k\cdot\vec p+\frac{\hbar^2k^2}{2m_e}$. Treat them as a small perturbation of the states at $\vec k=0$, with energies $E_n$. The first-order effect of $\vec k\cdot\vec p$ vanishes at an extremum, since the slope is zero there. To second order, for a nondegenerate level and $\vec k$ along $x$,

$$
\frac{m_e}{m_n^*}=1+\frac2{m_e}\sum_{j\ne n}\frac{|p_{nj}|^2}{E_n-E_j} ,
$$

where $p_{nj}$ is the matrix element of $p_x$ between the periodic parts of bands $n$ and $j$. This is the **$\vec k\cdot\vec p$ formula**. Bands above push the level down as $k$ grows and make the mass larger or negative. Bands below push it up and make the mass smaller. The nearest band counts most, because its energy difference is smallest. This is why semiconductors with small gaps tend to have light electrons.

## Worked examples

**A band from atomic orbitals.** A chain of atoms with spacing $a$ has a band $E=-2t\cos ka$, where the energy $t$ measures how easily an electron passes to the next atom. Then

$$
v=\frac{2ta}\hbar\sin ka,\qquad\frac1{m^*}=\frac{2ta^2}{\hbar^2}\cos ka .
$$

For $t=1\unit{eV}$ and $a=0.3\unit{nm}$ the mass at the bottom is $\hbar^2/2ta^2=0.42\,m_e$, and at the top it is $-0.42\,m_e$. Halfway up, at $k=\pi/2a$, the inverse mass is zero. The velocity has its largest value there, $9.1\times10^5\unit{m/s}$, and a small force does not change it.

**Around a gap.** The Bloch page treats the potential energy $-2U\cos(2\pi x/a)$ with $a=0.4\unit{nm}$ and $U=1\unit{eV}$. At $k=\pi/a$ its first two bands are separated by $1.99\unit{eV}$. The same plane-wave calculation gives a mass of $-0.265\,m_e$ at the top of the lower band and $+0.174\,m_e$ at the bottom of the upper one. The $\vec k\cdot\vec p$ formula, here applied around $k=\pi/a$, attributes almost all of this to the other band of the pair. That term is $\pm4.77$, so $m_e/m^*\approx1\pm4.77$, or $-0.265$ and $+0.173$.

**Gallium arsenide.** The conduction band has a minimum with $m^*=0.067\,m_e$ in all directions. In a field of $10^5\unit{V/m}$ the acceleration is $eE_\text{field}/m^*=2.6\times10^{17}\unit{m/s^2}$, against $1.8\times10^{16}\unit{m/s^2}$ in vacuum. In a magnetic field of $1\unit T$ the electron circles at the frequency $eB/2\pi m^*=418\unit{GHz}$, instead of $28\unit{GHz}$. The absorption of microwaves at this frequency, called **cyclotron resonance**, is a direct way to measure $m^*$.

**Silicon: a mass that depends on direction.** Silicon has six equivalent minima, called valleys. Around each the surfaces of constant energy are elongated ellipsoids, with mass $m_l=0.92\,m_e$ along the axis and $m_t=0.19\,m_e$ across it. Push an electron of one valley at $45^\circ$ to the axis. The two components of the acceleration are in the ratio $m_t/m_l$, and the acceleration points at $78^\circ$ from the axis. It is not parallel to the force.

Two different averages are then used. The number of states near the minima depends on the product of the masses, and the equivalent single mass is $(6^2m_lm_t^2)^{1/3}=1.06\,m_e$. The conductivity, summed over the six valleys, depends on the average of the inverse masses: $3/(1/m_l+2/m_t)=0.26\,m_e$. Both are correct answers to different questions.

## Negative mass and holes

At the top of a band $m^*<0$. The force still increases $\hbar\vec k$, but the ions, through Bragg reflection, take back more momentum than the force supplies, and the electron slows down. If a few states at the top of a band are empty, it is easier to follow them than the many electrons present. The band then behaves as if it held a few particles of charge $+e$ and positive mass $-m^*$, called **holes**.

## Checks

**Dimensions.** $\hbar^2k^2/E$ has units $\mathrm{(J\,s)^2\,m^{-2}/J}=\mathrm{J\,s^2/m^2}=\mathrm{kg}$.

**Free electron.** For $E=\hbar^2k^2/2m_e$ the tensor is $1/m_e$ times the identity. In the $\vec k\cdot\vec p$ formula all $p_{nj}$ vanish at $k=0$, because plane waves have definite momentum.

**Isolated atoms.** For $t\to0$ the band is flat and $m^*\to\infty$. An electron that cannot leave its atom does not accelerate.

**Whole band.** Averaged over the zone, $\cos ka$ gives zero. A full band has no net response to a uniform force.

## Common mistakes and limits

- **Thinking that the electron has lost or gained mass.** Its gravitational and inertial mass in vacuum are unchanged. The parameter $m^*$ describes a band.
- **Taking $m^*$ as one number for a material.** It depends on the band, the direction and the energy. Outside the parabolic region it varies with $\vec k$.
- **Averaging masses directly.** For transport the inverse masses add.
- **Using it for rapid changes.** The potential must vary little over a cell, and the force must be too weak to throw electrons across the gap.
- **Applying it where bands touch.** In graphene the energy is linear in $k$ near the touching points, and no parabola fits.

Interactions with other electrons and with lattice vibrations also change the measured mass. This part is not contained in the curvature of a band calculated for a fixed lattice.

## Connections

The effective mass condenses the bands of [Bloch's theorem](blochs-theorem.md) into the few numbers that matter near their edges. *Semiclassical electron dynamics* uses the equation of motion found here to describe transport, and *Doping* uses it to estimate how weakly an impurity binds an electron. The *Nearly free electron model* and the *Tight-binding model* give the curvature in two opposite limits.

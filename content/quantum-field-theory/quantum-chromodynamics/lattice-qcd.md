---
id: quantum-field-theory/quantum-chromodynamics/lattice-qcd
title: Lattice QCD
summary: Non-perturbative formulation of QCD on a discrete spacetime grid, evaluated numerically.
prerequisites: [quantum-field-theory/functional-integral/generating-functional, quantum-field-theory/non-abelian-gauge-theories/yang-mills-theory]
tags: [quantum-field-theory, qcd, lattice-gauge-theory, wilson-loop, monte-carlo]
aliases: [QCD su reticolo, teoria di gauge su reticolo]
references:
  - title: Lattice QCD
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lattice_QCD
    license: CC-BY-SA-4.0
    note: Checked Wilson's 1974 paper, quarks on sites and gluons on links, fermion doubling, continuum extrapolation, the sign problem and the accuracy of the proton mass.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At distances of the size of a proton the strong coupling is not small, and an expansion in Feynman diagrams is of no use. **Lattice QCD** computes the path integral of quantum chromodynamics directly. Spacetime is replaced by a grid of points with spacing $a$ in a finite box. The path integral then becomes an ordinary integral over a finite, though enormous, number of variables, and a computer estimates it by random sampling. The calculation is repeated on finer and larger grids, and the results are extrapolated to zero spacing. The grid is not a model of a granular spacetime. It is a definition of the theory that makes sense without small couplings. Kenneth Wilson formulated it in 1974, to study the confinement of quarks.

Natural units $\hbar = c = 1$ are used, with $\hbar c = 0.19733\unit{GeV\,fm}$ to convert. The gauge group is SU(3), with $D_\mu = \partial_\mu + igA_\mu$ and $A_\mu = A_\mu^aT^a$ as on the page on [Yang–Mills theory](../non-abelian-gauge-theories/yang-mills-theory.md).

## From oscillations to probabilities

In the [generating functional](../functional-integral/generating-functional.md) each history has the weight $e^{iS}$, a pure phase. Sums of phases cancel almost completely and cannot be sampled. Let time take imaginary values, $t = -i\tau$. The weight becomes $e^{-S_E}$, with $S_E$ the **Euclidean action**, in which the four directions enter in the same way. For the gluon field it is

$$
S_E = \int\dd^4x\;\tfrac14F^a_{\mu\nu}F^a_{\mu\nu} \ge 0 .
$$

The weight is real and positive, like the Boltzmann factor of statistical mechanics, and averages have the form

$$
\langle\mathcal O\rangle = \frac1Z\int\mathcal DA\;\mathcal O\,e^{-S_E} .
$$

**What imaginary time gives access to.** Let $\mathcal O$ be an operator that creates a hadron at rest. Inserting a complete set of states $|n\rangle$ with energies $E_n$ above the vacuum,

$$
C(\tau) = \langle\mathcal O(\tau)\mathcal O^\dagger(0)\rangle = \sum_n|\langle0|\mathcal O|n\rangle|^2\,e^{-E_n\tau} \;\longrightarrow\; |\langle0|\mathcal O|1\rangle|^2\,e^{-M\tau} .
$$

For large $\tau$ the lightest state with the quantum numbers of $\mathcal O$ dominates. The rate of decay is its mass $M$. This is how hadron masses are read off.

## Gluons live on the links

A quark field $\psi(x)$ is placed on each site. The product $\bar\psi(x)\psi(x + a\hat\mu)$, with $\hat\mu$ a unit vector along the grid, is not gauge invariant, because the two fields are multiplied by different matrices $\Omega(x)$ and $\Omega(x + a\hat\mu)$. A matrix is needed that carries colour from one site to the next. To each link we assign

$$
U_\mu(x) = e^{igaA_\mu(x)} \in \mathrm{SU(3)}, \qquad U_\mu(x) \to \Omega(x)\,U_\mu(x)\,\Omega^\dagger(x + a\hat\mu) .
$$

Then $\bar\psi(x)U_\mu(x)\psi(x + a\hat\mu)$ is invariant, and for small $a$ the difference $[U_\mu(x)\psi(x + a\hat\mu) - \psi(x)]/a$ tends to $\partial_\mu\psi + igA_\mu\psi = D_\mu\psi$. The basic variables are the matrices $U$, not the potentials. Gauge symmetry is exact at every spacing.

**The plaquette.** A product of links around a closed loop starts and ends at the same site, so its trace is invariant. The smallest loop is a square of side $a$:

$$
P_{\mu\nu}(x) = U_\mu(x)\,U_\nu(x + a\hat\mu)\,U_\mu^\dagger(x + a\hat\nu)\,U_\nu^\dagger(x) .
$$

On the Yang–Mills page the field strength was the rotation per unit area divided by $g$. Here this reads $P_{\mu\nu} \approx \exp(iga^2F_{\mu\nu})$ for small $a$, with $F_{\mu\nu} = F^a_{\mu\nu}T^a$. Expand the real part of the trace. The linear term vanishes because $\operatorname{Tr}T^a = 0$, and

$$
\operatorname{Re}\operatorname{Tr}(1 - P_{\mu\nu}) \approx \tfrac12g^2a^4\operatorname{Tr}(F_{\mu\nu}^2) = \tfrac14g^2a^4F^a_{\mu\nu}F^a_{\mu\nu} \quad(\text{no sum over }\mu, \nu).
$$

**The Wilson action** is therefore

$$
S = \beta\sum_\text{plaquettes}\left(1 - \tfrac13\operatorname{Re}\operatorname{Tr}P\right), \qquad \beta = \frac6{g^2} .
$$

Check the constant: each plaquette gives $\frac\beta3\cdot\frac14g^2a^4(F^a_{\mu\nu})^2 = \frac12a^4(F^a_{\mu\nu})^2$. The sum over the pairs $\mu < \nu$ is half the sum over all $\mu, \nu$, and $a^4\sum_x \to \int\dd^4x$, so $S \to \int\frac14F^a_{\mu\nu}F^a_{\mu\nu}$.

![Left: a plane of the lattice, with quarks on the sites, a matrix U on each link and a plaquette P, the product of four links around a square of side a. Right: mean plaquette of the pure SU(3) theory from a small simulation, dots, against β; it follows the strong-coupling series, solid line, at small β and approaches the weak-coupling law, dashed line, at large β](../../../figures/quantum-field-theory/quantum-chromodynamics/lattice-and-plaquette.svg)

The integral over each link uses the invariant measure of the group, for which the total volume is 1. It is finite, so no gauge fixing and no *ghosts* are needed to compute invariant quantities.

## Strong coupling: an area law

For small $\beta$, that is large $g$, one can expand $e^{-S}$ in powers of $\beta$, which is the opposite of perturbation theory. Up to a constant each plaquette contributes $1 + \frac\beta6(\operatorname{Tr}P + \operatorname{Tr}P^\dagger) + \dots$ Two integrals over the group are needed:

$$
\int\dd U\,U_{ij} = 0, \qquad \int\dd U\,U_{ij}U^\dagger_{kl} = \tfrac13\delta_{il}\delta_{jk} .
$$

Consider the **Wilson loop** $W(R, T)$, the mean of $\frac13\operatorname{Tr}$ of the links around a rectangle of $R\times T$ steps. Each of its links must be matched by a link in the opposite direction, or the integral is zero. The cheapest way is to tile the rectangle with $RT$ plaquettes. Each tile brings a factor $\frac\beta6$ from the expansion and $\frac13$ from the integration that glues it, so

$$
W(R, T) \approx \left(\frac\beta{18}\right)^{RT} = e^{-\sigma a^2RT}, \qquad \sigma a^2 = -\ln\frac\beta{18} .
$$

The loop describes a heavy quark and antiquark held at distance $Ra$ for a time $Ta$, for which $W \sim e^{-V(Ra)\,Ta}$. The potential is thus $V(r) = \sigma r$: it rises linearly, and quarks are confined. This holds on a coarse lattice. The physical limit lies at large $\beta$, where the expansion does not apply, and there the linear potential is found by simulation. The case $R = T = 1$ says that the mean plaquette starts as $\beta/18$, which can be tested.

## Worked example: a simulation

For the figure we generated configurations of the pure gluon theory on a periodic lattice with $6^4 = 1296$ sites. The **Metropolis method** proposes a small random change of one link and accepts it with probability $\min(1, e^{-\Delta S})$, where $\Delta S$ is the change of the action. After many steps the configurations appear with frequency proportional to $e^{-S}$, and the average of $\frac13\operatorname{Re}\operatorname{Tr}P$ over them estimates the mean plaquette.

At $\beta = 1$ the result is $0.0596 \pm 0.0003$. The first order gives $\beta/18 = 0.0556$, and with the next term, $\beta^2/216$, one has $0.0602$. At $\beta = 10$ the result is $0.784$, close to the weak-coupling value $1 - 2/\beta = 0.800$. At $\beta = 6$, a value used in many studies of the pure gluon theory, neither expansion is accurate and the simulation gives $0.595$.

**How large a real calculation is.** The number $\beta$ fixes $g$, and the spacing in femtometres follows afterwards, by computing one known quantity in units of $a$. For the pure gluon theory a published fit based on the force between heavy quarks gives $a = 0.093\unit{fm}$ at $\beta = 6$ if its reference length $r_0$ is taken as $0.5\unit{fm}$. Then:

- the largest momentum on the grid is $\pi/a = 6.7\unit{GeV}$;
- a pion of $135\unit{MeV}$ has $aM = 0.093\times0.135/0.19733 = 0.064$, so its correlation function loses only 6% per step;
- the box must be much larger than the pion's Compton wavelength. A usual rule is $ML \ge 4$, that is $L \ge 5.8\unit{fm}$, or 63 steps.

A lattice of $64^3\times128$ sites has $1.34\times10^8$ links. Each matrix has 8 real parameters, which makes $1.07\times10^9$ integration variables. With ten points per variable, a regular grid of integration points would need $10^{10^9}$ evaluations. Random sampling is the only practical way, and its statistical error falls as the inverse square root of the number of independent configurations.

## Quarks

Quark fields are *Grassmann variables*, anticommuting symbols, which a computer cannot sample. The integral over them is done exactly and gives a determinant for each flavour, so the weight becomes $\det(D[U] + m)\,e^{-S[U]}$, where $D[U] + m$ is a matrix acting on all sites, colours and spin components. It is the expensive part of a simulation.

**Doubling.** Replacing $\partial_\mu$ by a symmetric difference turns the momentum $p_\mu$ into $\frac1a\sin(ap_\mu)$. This vanishes at $p_\mu = 0$ and also at $p_\mu = \pi/a$. With four directions there are $2^4 = 16$ zeros, and one quark field describes 16 particles. Wilson's remedy is an extra term that gives the 15 copies masses of order $1/a$. It breaks the chiral symmetry of massless quarks at finite $a$. Other formulations trade this for other costs.

## The physical limit

Three extrapolations or adjustments connect the simulation with nature: $a \to 0$, box size $L \to \infty$, and quark masses tuned until chosen hadron masses, for example those of the pion and the kaon, are right. The coupling is not a free parameter in the final result. Asymptotic freedom implies that $g \to 0$ as $a \to 0$ while physical masses stay fixed, so choosing $\beta$ amounts to choosing $a$. Once the quark masses and one scale are fixed, everything else is a prediction. The mass of the proton has been obtained in this way with an error below 2%.

## Checks

- **Dimensions.** $gaA$ and $a^2F$ are pure numbers, and so are $\beta$ and $S$. Lattice results are pure numbers such as $aM$; only ratios have a direct physical meaning.
- **Free limit.** For $\beta \to \infty$ the weight forces every $P \to 1$ and the mean plaquette tends to 1.
- **Large loops.** In the strong-coupling formula, doubling the area squares $W$, as an energy proportional to the distance requires.

## Common mistakes and limits

- **Thinking that the lattice breaks gauge invariance.** It breaks rotations and translations to those of the grid. These symmetries return as $a \to 0$.
- **Taking strong coupling as a proof of confinement in QCD.** The same expansion gives an area law for the U(1) theory, although electric charges are not confined in nature. What matters is that SU(3) has no transition separating strong coupling from the continuum limit. This is supported by simulations, not by a mathematical proof.
- **Expecting real-time answers directly.** Masses and static quantities are natural in imaginary time. Scattering and transport need indirect methods.
- **Forgetting the sign problem.** With a nonzero density of quarks the determinant is complex and cannot serve as a probability. Matter at the density inside neutron stars is therefore mostly beyond the method.

## Connections

The page turns the [generating functional](../functional-integral/generating-functional.md) and [Yang–Mills theory](../non-abelian-gauge-theories/yang-mills-theory.md) into a numerical method, based on the [Metropolis algorithm](../../computational-physics/computational-methods/metropolis-algorithm.md). Its linear potential is the starting point of the page on *confinement*. Its results fix quark masses and the strong coupling used in *perturbative QCD*, and they test the picture of light pions of *chiral symmetry*.

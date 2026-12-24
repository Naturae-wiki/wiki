---
id: nuclear-physics/nuclear-models/collective-model
title: Collective model
summary: Vibrations and rotations of the nuclear surface account for low-lying excitations.
prerequisites:
  - nuclear-physics/nuclear-models/liquid-drop-model
  - nuclear-physics/nuclear-models/nuclear-shell-model
tags: [nuclear-physics, collective-motion, rotational-bands, nuclear-vibrations, moment-of-inertia]
aliases: [modello collettivo, modello collettivo del nucleo]
references:
  - title: Aage Bohr
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Aage_Bohr
    license: CC-BY-SA-4.0
    note: Checked the history only, i.e. Rainwater's 1950 idea, Bohr's 1951 paper, the Bohr-Mottelson papers of 1952-1953 with rotational spectra, and the 1975 Nobel Prize.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In the [shell model](nuclear-shell-model.md), exciting a nucleus with even numbers of protons and neutrons means breaking a pair or lifting a nucleon to a higher level, which costs one or two MeV at least. Yet erbium-166 has an excited state at only $0.081\unit{MeV}$, followed by a regular ladder of others. No single nucleon can do that. The **collective model** explains such states as motions in which many nucleons take part together: the surface of the nucleus vibrates, or a deformed nucleus turns as a whole. The pattern of the energies tells which of the two is happening.

## The idea in words

Think again of the charged drop of the [liquid drop model](liquid-drop-model.md). If its equilibrium shape is a sphere, a small push makes it oscillate between slightly elongated and slightly flattened shapes. In quantum mechanics the energy of an oscillation comes in equal steps, called **phonons**.

If the equilibrium shape is already elongated, another motion is possible. The nucleus can keep its shape and rotate end over end. The energies are then those of a rotor and grow roughly as the square of the angular momentum.

A perfect quantum sphere cannot rotate in this sense. Turning it produces exactly the same state, so there is no new state and no energy to assign. Collective rotation is a sign of deformation.

Which case applies is decided by the shells. Close to the closed shells, at the *magic numbers*, nuclei are spherical. With many nucleons in partly filled shells, their orbits pull the common potential into a deformed shape, which in turn favours those orbits.

## Precise statement

Describe the surface at each instant by its distance from the centre in the direction $(\theta,\varphi)$:

$$
R(\theta,\varphi) = R_0\Big[1+\sum_{\mu=-2}^{2}\alpha_\mu Y_{2\mu}^*(\theta,\varphi)\Big].
$$

Here $R_0$ is the radius of the sphere, $Y_{2\mu}$ are the spherical harmonics of order two, and the five dimensionless numbers $\alpha_\mu$ are the coordinates of the motion. This is the **quadrupole** deformation, the lowest one that matters: order zero would change the volume and order one would only displace the whole nucleus. A term needed at second order to keep the volume fixed is understood.

**Vibrations about a sphere.** For small $\alpha_\mu$ the energy is that of five equal oscillators with mass parameter $D$ and stiffness $C$,

$$
E = \tfrac12D\sum_\mu|\dot\alpha_\mu|^2+\tfrac12C\sum_\mu|\alpha_\mu|^2,\qquad E_n = \left(n+\tfrac52\right)\hbar\omega,\quad\omega = \sqrt{C/D},
$$

where $n = 0,1,2,\dots$ is the number of phonons and $\hbar$ the reduced Planck constant. Each phonon carries angular momentum $2$ and positive parity.

**Rotations of a deformed nucleus.** For a nucleus with an axis of symmetry and spin $0$ in the ground state,

$$
E_J = \frac{\hbar^2}{2\mathcal I}\,J(J+1),\qquad J^\pi = 0^+,2^+,4^+,6^+,\dots
$$

where $\mathcal I$ is the moment of inertia about an axis perpendicular to the symmetry axis. The states form a **rotational band**.

## Derivation: a vibrating drop

**Stiffness.** The liquid drop page found that stretching a sphere to the half-length $c = R_0(1+\epsilon)$ costs $\tfrac15\epsilon^2(2E_{s0}-E_{c0})$, with $E_{s0}$ and $E_{c0}$ its surface and Coulomb energies. For a deformation with only $\alpha_0$, the shape is that spheroid to first order, and the value of $Y_{20}$ at $\theta = 0$ gives $\epsilon = \sqrt{5/(4\pi)}\,\alpha_0$. The cost is $\alpha_0^2(2E_{s0}-E_{c0})/(4\pi)$. Setting this equal to $\tfrac12C\alpha_0^2$,

$$
C = \frac{2E_{s0}-E_{c0}}{2\pi}.
$$

**Mass parameter.** Assume that the liquid is incompressible, of density $\rho$, and flows without whirls. Then the velocity is the gradient of a potential $\Phi$ satisfying Laplace's equation. The solution regular at the centre is $\Phi = kr^2Y_{20}$. At the surface the radial velocity must be $R_0\dot\alpha_0Y_{20}$, so $2kR_0 = R_0\dot\alpha_0$ and $k = \dot\alpha_0/2$. The kinetic energy becomes a surface integral,

$$
\frac\rho2\int|\nabla\Phi|^2\dd V = \frac\rho2\oint\Phi\,\frac{\partial\Phi}{\partial r}\,\dd S = \frac\rho2\cdot\frac{\dot\alpha_0R_0^2}2\cdot R_0\dot\alpha_0\cdot R_0^2 = \frac{\rho R_0^5}4\,\dot\alpha_0^2 ,
$$

because the integral of $Y_{20}^2$ over all directions is $1$. Comparing with $\tfrac12D\dot\alpha_0^2$ gives $D = \rho R_0^5/2 = 3MR_0^2/(8\pi)$, with $M$ the mass of the nucleus.

**The levels.** One phonon gives a $2^+$ state. Two phonons are identical bosons, so only symmetric combinations of two angular momenta $2$ are allowed: $J = 0, 2, 4$. The count confirms it: five one-phonon states make $5\times6/2 = 15$ symmetric pairs, and $1+5+9 = 15$. A vibrator has a triplet $0^+,2^+,4^+$ at twice the energy of the first $2^+$.

## Derivation: a rotating nucleus

A classical body turning with angular momentum $\vec J$ about an axis perpendicular to its symmetry axis has energy $\vec J^{\,2}/(2\mathcal I)$. Replacing $\vec J^{\,2}$ by its quantum value $J(J+1)\hbar^2$ gives the formula above. The orientation of the symmetry axis is described by the wave function $Y_{JM}(\theta,\varphi)$, with $M$ the projection of $J$. A half turn that exchanges the two ends leaves the nucleus unchanged, so the wave function must not change either. Since $Y_{JM}$ acquires the factor $(-1)^J$, only even $J$ survive.

The unknown $\mathcal I$ drops out of ratios. With $E(J^+)$ the energy of the lowest state of spin $J$,

$$
\frac{E(4^+)}{E(2^+)} = \frac{4\times5}{2\times3} = 3.33\ \text{for a rotor},\qquad 2\ \text{for a vibrator}.
$$

This single ratio is the quickest test of the character of an even-even nucleus.

![Lowest levels divided by the energy of the first 2+ state. The ideal vibrator, dashed, has equal steps and cadmium-114 shows a split triplet near 2. Erbium-166 has levels at 3.29 and 6.77, close to the values 3.33 and 7 of the ideal rotor, dashed](../../../figures/nuclear-physics/nuclear-models/vibrational-and-rotational-spectra.svg)

## Worked examples

**Erbium-166, a rotor.** The measured energies of the $2^+$, $4^+$, $6^+$ and $8^+$ states are $80.6$, $265.0$, $545.5$ and $911.2\unit{keV}$. From the first, $\hbar^2/(2\mathcal I) = 80.6/6 = 13.43\unit{keV}$. The formula then predicts $268.7$, $564.2$ and $967.2\unit{keV}$ for the others. The errors are $1.4\%$, $3.4\%$ and $6.1\%$, always in the same direction: the nucleus stretches and its pairs weaken as it spins faster, and $\mathcal I$ increases.

**What is rotating?** The value above corresponds to $\mathcal I = 37.2\,\hbar^2/\mathrm{MeV}$. Take a uniform spheroid with half-axes $c = 8.01\unit{fm}$ and $a = 6.00\unit{fm}$, the shape inferred from the quadrupole moment of its neighbour erbium-167. As a rigid body it has $\mathcal I_\text{rig} = \tfrac15M(a^2+c^2) = 79.5\,\hbar^2/\mathrm{MeV}$. If instead only a wave travels around the surface of a fluid without whirls, then

$$
\mathcal I_\text{irr} = \left(\frac{c^2-a^2}{c^2+a^2}\right)^2\mathcal I_\text{rig} = 0.079\,\mathcal I_\text{rig} = 6.3\,\hbar^2/\mathrm{MeV}.
$$

The measured value is $0.47\,\mathcal I_\text{rig}$, between the two. A nucleus is neither a solid nor a simple fluid. Pairing makes it behave partly like a superfluid.

**Cadmium-114, nearly a vibrator.** The first $2^+$ state is at $558.5\unit{keV}$, and states $0^+$, $2^+$, $4^+$ follow at $1134.5$, $1209.7$ and $1283.7\unit{keV}$, that is $2.03$, $2.17$ and $2.30$ times higher. The pattern is right, the equality only approximate. Other levels not of this type lie close by, and measured rates of gamma transitions from the higher states do not all fit the picture, so how far cadmium-114 is a true vibrator is still debated.

The drop formula for its frequency does less well. With the mass-formula coefficients, $E_{s0} = 430.2\unit{MeV}$ and $E_{c0} = 332.2\unit{MeV}$, so $C = 84.1\unit{MeV}$. With $R_0 = 1.2\times114^{1/3} = 5.82\unit{fm}$, $D = 11.0\,\hbar^2/\mathrm{MeV}$. Then $\hbar\omega = \sqrt{84.1/11.0} = 2.8\unit{MeV}$, five times the observed energy. The *kinds* of motion follow from the drop, but the stiffness and the inertia depend on the shells.

## Checks

- **Dimensions.** $\hbar^2/\mathcal I$ has units $\mathrm{(J\,s)^2/(kg\,m^2)} = \mathrm J$. Since $\alpha_\mu$ is a pure number, $C$ is an energy and $D$ a moment of inertia, so $\sqrt{C/D}$ is a frequency.
- **Spherical limit.** For $c\to a$, $\mathcal I_\text{irr}\to0$ and the rotational energies go to infinity: a sphere has no rotational band, as argued above.
- **Stability limit.** $C$ vanishes when $E_{c0} = 2E_{s0}$, the condition found for the drop to lose its spherical shape.

## Common mistakes and limits

- **Looking for $1^+$ or $3^+$ in the ground-state band.** The symmetry of the shape removes them.
- **Computing $\mathcal I$ for a rigid body** and expecting the measured spacing. It would give $38\unit{keV}$ instead of $81$ in erbium-166.
- **Assuming that every nucleus is one or the other.** Many ratios lie between $2$ and $3.33$. Near closed shells the ratio is often below $2$, and neither picture applies.
- **Treating the model as a rival of the shell model.** Collective motion is made of nucleons in orbits, moving in step.
- **Extending bands without limit.** At high spin, breaking a pair can become cheaper than rotating faster, and the regular pattern is interrupted.

## Connections

James Rainwater suggested in 1950 that nucleons in outer orbits deform the core. Aage Bohr, who had reached the same idea independently, and Ben Mottelson developed the theory and compared it with rotational spectra in 1952 and 1953; the three shared the 1975 Nobel Prize in Physics. The model joins the [liquid drop](liquid-drop-model.md) to the [shell model](nuclear-shell-model.md). The next page, *Deformed nuclei*, treats bands built on nuclei with odd $A$ and the link with quadrupole moments. The gamma rays emitted down a band are an application of *Gamma decay*.

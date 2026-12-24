---
id: quantum-mechanics/origins/stern-gerlach-experiment
title: Stern-Gerlach experiment
summary: Deflection of a beam of atoms in an inhomogeneous magnetic field into discrete spots, revealing quantized
  spin.
prerequisites:
- quantum-mechanics/origins/bohr-model
tags: [quantum-mechanics, spin, magnetic-moment, space-quantization, atomic-beams]
aliases: [esperimento di Stern e Gerlach, esperimento di Stern-Gerlach]
references:
  - title: Stern–Gerlach experiment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stern%E2%80%93Gerlach_experiment
    license: CC-BY-SA-4.0
    note: Checked the dates (idea 1921, experiment 1922, spin 1925, hydrogen 1927), the reason for using neutral atoms and the behaviour of analysers in sequence.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A small magnet can point in any direction, so its component along a chosen axis can take any value between a minimum and a maximum. The Stern-Gerlach experiment asked whether this is true of an atom. Otto Stern proposed it in 1921, and he and Walther Gerlach carried it out in Frankfurt in 1922. They sent a beam of silver atoms through a strongly non-uniform magnetic field. The beam did not spread into a continuous band. It split in two. The component of the atom's magnetic moment along the field takes only two values, which we now know to be those of the spin of a single electron.

## The idea in words

In a uniform magnetic field, a small magnet is turned but not pushed: the pull on its north pole cancels the push on its south pole. If the field is stronger at one pole than at the other, the two forces no longer cancel and the magnet is pulled sideways. The force depends on how the magnet is oriented. Aligned with the field, it is drawn towards the strong region; aligned against it, it is driven away; lying across the field, it feels no net force along the field direction.

The apparatus is therefore a sorting machine. It converts the magnetic component of each atom along one axis into a position on a screen. A continuous range of components gives a continuous smear, and a few allowed components give a few separate lines.

![Left: atoms leave an oven, pass through slits and are deflected between a sharp-edged and a grooved pole onto a plate. Right: expected density of atoms on the plate against deflection; randomly directed classical moments (dashed) pile up in the centre, two opposite values (solid) leave the centre empty and give two peaks](../../../figures/quantum-mechanics/origins/stern-gerlach-pattern.svg)

## Precise statement

Let the beam travel along $x$ and let the field $\vec B$ (in tesla, $\mathrm T$) and its variation point mainly along $z$. An atom with magnetic moment $\vec\mu$ (in $\mathrm{J/T}$) feels along $z$ the average force

$$
F_z = \mu_z\,G, \qquad G = \frac{\partial B_z}{\partial z}
$$

where $G$ is the field gradient (in $\mathrm{T/m}$) and $\mu_z$ the component of the moment along the field. For silver atoms in their lowest state the experiment finds only

$$
\mu_z = \pm\mu_\text{B}, \qquad \mu_\text{B} = \frac{e\hbar}{2m_e} = 9.274\times10^{-24}\unit{J/T}.
$$

The original measurement was much coarser, but modern values of the moment agree with this to about 0.1%. Here $\mu_\text{B}$ is the **Bohr magneton**, $e$ the elementary charge, $m_e$ the electron mass and $\hbar$ Planck's constant divided by $2\pi$.

## Derivation

**The natural unit of moment.** In the [Bohr model](bohr-model.md) an electron circles with speed $v$ at radius $r$. It passes a given point $v/2\pi r$ times per second, so it is a current $I = ev/2\pi r$ around an area $\pi r^2$. The magnetic moment is current times area, $\mu = evr/2$. Its angular momentum is $L = m_e v r$, so

$$
\mu = \frac{e}{2m_e}L
$$

directed opposite to $\vec L$ because the electron is negative. With $L = \hbar$, the smallest value in the Bohr model, $\mu = \mu_\text{B}$. The old theory of Bohr and Sommerfeld also claimed that the *direction* of $\vec L$ in a field is restricted. This was called space quantization, and it was what Stern set out to test.

**The force.** The energy of a moment in a field is $U = -\vec\mu\cdot\vec B$. The force on a neutral atom is minus the gradient of $U$, and near the axis of the beam

$$
\vec F = \nabla(\mu_x B_x + \mu_y B_y + \mu_z B_z)
$$

A magnetic field has zero divergence, so a gradient along $z$ needs another one across it. With poles that are long in the beam direction $x$, the field near the axis is $B_y = -Gy$, $B_z = B_0 + Gz$, and then $F_z = \mu_z G$ and $F_y = -\mu_y G$. The second force averages to zero. The strong field $B_0$ exerts a torque that makes the moment precess rapidly about $z$, so $\mu_y$ oscillates around zero while $\mu_z$ stays constant. Only $F_z$ accumulates.

**The deflection.** An atom of mass $m$ and speed $v$ spends a time $t = L_\text{m}/v$ in a magnet of length $L_\text{m}$. With the plate directly at the exit, the displacement under the constant acceleration $\mu_z G/m$ is

$$
z = \frac12\,\frac{\mu_z G}{m}\left(\frac{L_\text{m}}{v}\right)^2
$$

**The pattern.** The atoms do not all have the same speed, so each line is blurred. In a beam escaping from an oven at absolute temperature $T$, the flux of atoms with speed $v$ is proportional to $v^3 e^{-mv^2/2kT}$, where $k$ is the Boltzmann constant. One factor $v$ beyond the [distribution of speeds in the gas](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md) appears because fast atoms escape more often. Define $z_0 = \mu_\text{B}GL_\text{m}^2/(4kT)$. Then $z = z_0/u$, with $u = mv^2/2kT$ distributed as $u\,e^{-u}$. Changing variable, the atoms with $\mu_z = +\mu_\text{B}$ land with density

$$
\rho(z) = u\,e^{-u}\left|\frac{\dd u}{\dd z}\right| = \frac{z_0^2}{z^3}\,e^{-z_0/z}, \qquad z>0
$$

Setting the derivative of $\ln\rho$ to zero gives $-3/z + z_0/z^2 = 0$, so the peak lies at $z = z_0/3$. The atoms with $-\mu_\text{B}$ give the mirror image. The density vanishes at $z = 0$, because no atom is fast enough to go undeflected. For classical moments with random directions, all values of $\mu_z$ between $-\mu_\text{B}$ and $+\mu_\text{B}$ are equally likely, and averaging over them gives a single hump whose *maximum* is at the centre. The two hypotheses disagree most where it is easiest to look.

## Worked example: how far do silver atoms move?

Choose illustrative values of realistic size: gradient $G = 1000\unit{T/m}$, magnet length $L_\text{m} = 3.5\unit{cm}$, oven temperature $T = 1300\unit{K}$, silver atom mass $m = 107.87\unit{u} = 1.791\times10^{-25}\unit{kg}$.

- Force: $F = \mu_\text{B}G = 9.27\times10^{-21}\unit{N}$, tiny, but over 5000 times the weight of the atom.
- Acceleration: $F/m = 5.18\times10^4\unit{m/s^2}$.
- Typical speed: $\sqrt{3kT/m} = 548\unit{m/s}$, so the time in the magnet is $0.035/548 = 6.38\times10^{-5}\unit{s}$.
- Deflection: $\tfrac12(5.18\times10^4)(6.38\times10^{-5})^2 = 1.05\times10^{-4}\unit{m}$, about $0.1\unit{mm}$ each way.

The two groups are separated by about $0.2\unit{mm}$. For comparison, $z_0 = 0.158\unit{mm}$, so the peaks of the blurred pattern lie at $\pm0.053\unit{mm}$. The slit must be much narrower than this. The original one was only $0.03$ to $0.04\unit{mm}$ wide, and exposures took hours.

**Is the averaging justified?** In a field of $0.1\unit{T}$ the moment of an electron spin precesses at $2\mu_\text{B}B/h = 2.8\times10^9\unit{Hz}$, that is about 180,000 turns during the flight. The sideways force averages out very well.

## What the two spots mean

The result was first read as a success for space quantization, since the old theory allowed two orientations for an orbit with $L = \hbar$. That reading was a coincidence. In modern quantum mechanics an orbital angular momentum with quantum number $\ell$ has $2\ell+1$ components, always an odd number, so orbital motion cannot give two spots. In silver the 46 inner electrons and the outer electron together have zero orbital angular momentum.

The explanation came in 1925, when George Uhlenbeck and Samuel Goudsmit proposed that the electron has an angular momentum of its own, the **spin**, whose component along any axis is $+\hbar/2$ or $-\hbar/2$. For the moment to be one full Bohr magneton, spin must be twice as magnetic as orbital motion: $\mu_z = -g\,(e/2m_e)\,S_z$ with $g \approx 2$ and $S_z = \pm\hbar/2$. In 1927 Phipps and Taylor found the same doublet with hydrogen, which has only one electron.

## Analysers in sequence

Block the lower beam, and send the upper one through a second identical magnet. All atoms go up again: the result is repeatable. If the second magnet is instead turned by $90^\circ$, to sort along $y$, the beam splits into two equal halves. Take one of these halves and measure along $z$ again. Both results return, with equal frequency, although every atom had been selected as "up". The atom does not carry definite values of $\mu_z$ and $\mu_y$ together. For a second magnet tilted by an angle $\alpha$, quantum mechanics predicts that a fraction $\cos^2(\alpha/2)$ goes to the upper beam.

## Checks

**Dimensions.** $\mu_z G$ is in $(\mathrm{J/T})(\mathrm{T/m}) = \mathrm{J/m} = \mathrm N$, and $\mu_\text{B}GL_\text{m}^2/kT$ is in $\mathrm{N\,m^2/J} = \mathrm m$.

**Limiting cases.** For $G\to0$ the deflection vanishes and a uniform field produces one line. For $\alpha = 0$ the fraction $\cos^2(\alpha/2)$ is 1, and for $\alpha = 180^\circ$ it is 0, as it must be when "up" and "down" are exchanged.

**Equal spots.** At $0.1\unit{T}$ the energy $\mu_\text{B}B$ is only $5\times10^{-5}$ of $kT$, so the oven favours neither orientation.

## Common mistakes

- **Thinking that a strong field is enough.** The gradient separates the atoms. A uniform field only makes the moment precess.
- **Using free electrons.** The ordinary magnetic force on a moving charge would swamp the effect: for a charge $e$ at $548\unit{m/s}$ in $0.1\unit{T}$ it is about 1000 times larger than $\mu_\text{B}G$. Neutral atoms avoid it.
- **Saying that Stern and Gerlach discovered spin.** They found two values of $\mu_z$. The idea of spin came three years later.
- **Picturing atoms that already point up or down.** The measurements in sequence show that the outcome along one axis is not a pre-existing label that survives a measurement along another.
- **Expecting two spots for every atom.** The number of spots depends on the total angular momentum. An atom whose total angular momentum is zero gives one.

## Connections

The page builds on the [Bohr model](bohr-model.md), whose quantized angular momentum sets the size of the moment. The rapid turning of the moment is the magnetic counterpart of the [precession](../../mechanics/rigid-body/precession-and-nutation.md) of a gyroscope. The two-valued result is the starting point of *Spin* and of the *Pauli matrices*, and the two beams are the standard example of a two-state system in [Dirac notation](../postulates-and-formalism/dirac-notation.md). The sequence of analysers introduces *Quantum measurement* and observables that do not commute.

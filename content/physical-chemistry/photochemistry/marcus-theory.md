---
id: physical-chemistry/photochemistry/marcus-theory
title: "Marcus theory of electron transfer"
summary: "The rate of electron transfer from the reorganisation energy and the driving force, and the inverted region."
prerequisites: [physical-chemistry/chemical-kinetics/transition-state-theory, general-chemistry/chemical-reactions/redox-reactions]
tags: [electron-transfer, marcus-theory, reorganisation-energy, redox, chemical-kinetics]
aliases: ["Teoria di Marcus", "Trasferimento elettronico", "Regione invertita di Marcus"]
references:
  - title: "Marcus theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Marcus_theory"
    license: "CC-BY-SA-4.0"
    note: "Inner and outer reorganisation energies and their variables, barrier of one quarter for self-exchange, inverted region confirmed in 1984, Nobel Prize 1992; formulas derived here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The simplest reaction in chemistry would seem to be the passage of one electron between two ions in water:

$$
\mathrm{Fe^{2+} + {}^{*}Fe^{3+} \rightarrow Fe^{3+} + {}^{*}Fe^{2+}}
$$

The star marks one nucleus so that we can tell the two apart. No bond is broken, the products are the same as the reactants, and an electron is very light. Yet the reaction has a barrier. Where does it come from?

The answer is that the electron is not the problem: its surroundings are. The water around a triply charged ion is held more tightly, and is more strongly oriented, than around a doubly charged one. The electron jumps in a time so short that the heavy nuclei stand still. If it jumped at a random moment, it would leave each ion with surroundings suited to the other charge, a state of high energy, and nothing would supply that energy. So the surroundings must change *first*, by a chance fluctuation, to a compromise in which the electron has the same energy on either side. The barrier is the cost of this preparation. In the 1950s and 1960s Rudolph Marcus turned the idea into a simple formula, and received the Nobel Prize in Chemistry for it in 1992.

## The two quantities that matter

Consider a donor D and an acceptor A, close together: $\mathrm{D + A \rightarrow D^+ + A^-}$.

- The **driving force** is $-\Delta_rG^\circ$, where $\Delta_rG^\circ$ is the reaction Gibbs energy of the transfer in $\mathrm{J/mol}$. It says how far downhill the products lie.
- The **reorganisation energy** $\lambda$, also in $\mathrm{J/mol}$, is the Gibbs energy needed to push the reactants, *without moving the electron*, into the arrangement of nuclei that is the equilibrium one for the products. It is always positive.

Do not confuse this $\lambda$ with a wavelength. It has two parts, $\lambda = \lambda_\text{i}+\lambda_\text{o}$. The *inner* part comes from bond lengths and angles in D and A, for example the metal-water distances. The *outer* part comes from the solvent molecules further away, which must turn.

## Derivation: two parabolas

Describe the arrangement of all the nuclei with one coordinate $x$, chosen so that $x = 0$ is the equilibrium arrangement of the reactants and $x = 1$ that of the products. Marcus assumed that the Gibbs energy rises as the square of the displacement, as for a spring, with the same curvature for both states. By the definition of $\lambda$ the reactant curve must have the value $\lambda$ at $x=1$. Therefore

$$
G_\text{R}(x) = \lambda x^2, \qquad G_\text{P}(x) = \lambda(x-1)^2+\Delta_rG^\circ
$$

The electron can pass where the two curves cross, because there no energy has to be found or lost at the moment of the jump. Setting $G_\text{R} = G_\text{P}$ at $x = x^\ddagger$:

$$
\lambda x^{\ddagger2} = \lambda x^{\ddagger2}-2\lambda x^\ddagger+\lambda+\Delta_rG^\circ
\quad\Rightarrow\quad
x^\ddagger = \frac{\lambda+\Delta_rG^\circ}{2\lambda}
$$

The height of the crossing above the bottom of the reactant curve is the Gibbs energy of activation:

$$
\Delta^\ddagger G^\circ = \lambda x^{\ddagger2} = \frac{(\lambda+\Delta_rG^\circ)^2}{4\lambda}
$$

As in [transition state theory](../chemical-kinetics/transition-state-theory.md), the rate constant contains the exponential of this barrier:

$$
k_\text{ET} = A\,\exp\!\left[-\frac{(\lambda+\Delta_rG^\circ)^2}{4\lambda RT}\right]
$$

This is the **Marcus equation**. *Units:* the numerator is an energy squared and the denominator is another, so the exponent is a pure number.

The factor $A$ depends on how strongly the orbitals of D and A interact. If the interaction is strong, the electron passes nearly every time the crossing is reached. If it is weak, most crossings are wasted. In that second case (called *non-adiabatic*) quantum mechanics gives, with energies per molecule,

$$
A = \frac{2\pi}{\hbar}\,\frac{H_\text{AB}^2}{\sqrt{4\pi\lambda k_\text{B}T}}
$$

where $H_\text{AB}$ is the **electronic coupling**, $\hbar$ the reduced Planck constant and $k_\text{B}$ the Boltzmann constant. The coupling falls roughly exponentially as D and A are moved apart, so distance limits the rate even when there is no barrier at all.

## Three regimes

![Left: Gibbs energy of the reactants (solid) and of three product states along the coordinate of solvent and bonds; dots mark the crossings. Product a has zero driving force, b a driving force equal to the reorganisation energy, c a larger one. Right: logarithm of the rate constant for a reorganisation energy of 100 kJ/mol, with the same three cases marked; beyond b the rate falls.](../../../figures/physical-chemistry/photochemistry/marcus-parabolas-and-inverted-region.svg)

1. **Normal region**, $-\Delta_rG^\circ<\lambda$ (from a to b). More driving force lowers the crossing point and the reaction speeds up, as intuition expects. At $\Delta_rG^\circ = 0$, as in the iron exchange, the barrier is $\lambda/4$.
2. **No barrier**, $-\Delta_rG^\circ = \lambda$ (b). The product curve passes through the bottom of the reactant curve. The rate is at its maximum, $k_\text{ET} = A$.
3. **Inverted region**, $-\Delta_rG^\circ>\lambda$ (c). The crossing climbs up the *other* side of the reactant curve. A more favourable reaction becomes *slower*.

For numbers take $\lambda = 100\unit{kJ/mol}$ and $H_\text{AB}$ equal to $1\unit{meV}$ per molecule, at $298\unit{K}$. Then $A = 1.65\times10^{10}\unit{s^{-1}}$ and

| $\Delta_rG^\circ$ / $\mathrm{(kJ/mol)}$ | $\Delta^\ddagger G^\circ$ / $\mathrm{(kJ/mol)}$ | $k_\text{ET}$ / $\mathrm{s^{-1}}$ |
|---|---|---|
| $0$ | $25$ | $6.9\times10^{5}$ |
| $-50$ | $6.25$ | $1.3\times10^{9}$ |
| $-100$ | $0$ | $1.7\times10^{10}$ |
| $-150$ | $6.25$ | $1.3\times10^{9}$ |
| $-200$ | $25$ | $6.9\times10^{5}$ |

*Check of the second line:* $(100-50)^2/400 = 6.25\unit{kJ/mol}$, and $e^{-6.25/2.478} = 0.080$, which multiplied by $A$ gives $1.3\times10^{9}\unit{s^{-1}}$.

The inverted region was a prediction, and for a long time nobody saw it. When D and A move freely in solution they must first diffuse together, and for very favourable reactions that is the slow part: the measured rate levels off instead of falling. In 1984 Miller, Calcaterra and Closs fixed donor and acceptor at the two ends of a rigid molecule, which removes diffusion, and observed the fall.

## Estimating the solvent part

For two spheres of radii $a_1$ and $a_2$ whose centres are at distance $r$, treating the solvent as a uniform medium, Marcus found, per molecule,

$$
\lambda_\text{o} = \frac{e^2}{4\pi\varepsilon_0}\left(\frac1{2a_1}+\frac1{2a_2}-\frac1r\right)\left(\frac1{\varepsilon_\text{op}}-\frac1{\varepsilon_\text{s}}\right)
$$

Here $e$ is the elementary charge and $\varepsilon_0$ the vacuum permittivity. The solvent enters through two relative permittivities. The *static* one, $\varepsilon_\text{s}$, includes everything; the *optical* one, $\varepsilon_\text{op}$ (the square of the refractive index), includes only the electrons of the solvent, which are fast enough to follow the jump and need no preparation. The difference isolates the slow part, the turning of the molecules.

**Example.** Take $a_1 = a_2 = 0.35\unit{nm}$ in contact, so $r = 0.70\unit{nm}$, in water with $\varepsilon_\text{op} = 1.78$ and $\varepsilon_\text{s} = 78.4$. With $e^2/4\pi\varepsilon_0 = 1.440\unit{eV\,nm}$,

$$
\lambda_\text{o} = 1.440\times\frac{1}{0.70}\times\left(0.5618-0.0128\right) = 1.13\unit{eV},
\quad\text{that is } 109\unit{kJ/mol}
$$

For an exchange with $\Delta_rG^\circ = 0$ this alone costs $109/4 = 27\unit{kJ/mol}$. *Limits:* in a non-polar solvent $\varepsilon_\text{s}\approx\varepsilon_\text{op}$ and $\lambda_\text{o}$ vanishes, since there are no permanent dipoles to turn. Larger ions, with a more diffuse charge, disturb the solvent less and exchange faster, other things being equal.

## The cross relation

The reorganisation energy of a reaction between two different couples is roughly the mean of those of the two self-exchanges, $\lambda_{12} = \frac12(\lambda_{11}+\lambda_{22})$, because each partner contributes its own half. Expand the barrier:

$$
\Delta^\ddagger G^\circ_{12} = \frac{\lambda_{12}}4+\frac{\Delta_rG^\circ}2+\frac{(\Delta_rG^\circ)^2}{4\lambda_{12}}
$$

If the driving force is small compared with $\lambda_{12}$, drop the last term. With $\lambda_{12}/4 = \frac12\left(\lambda_{11}/4+\lambda_{22}/4\right)$, equal prefactors and $K_{12} = e^{-\Delta_rG^\circ/RT}$, the exponentials combine into

$$
k_{12}\approx\sqrt{k_{11}\,k_{22}\,K_{12}}
$$

So the rate of a [redox reaction](../../general-chemistry/chemical-reactions/redox-reactions.md) can be predicted from two self-exchange rates and one equilibrium constant. For instance, $k_{11} = 10$ and $k_{22} = 1000\unit{L\,mol^{-1}\,s^{-1}}$ with $K_{12} = 10^6$ give $k_{12} = 10^5\unit{L\,mol^{-1}\,s^{-1}}$.

## Common mistakes and limits

- **"The more favourable, the faster."** This holds only in the normal region. Thermodynamics and kinetics are linked here, but by a parabola.
- **Taking $\lambda$ for the activation energy.** At zero driving force the barrier is a quarter of it.
- **Applying the theory to any redox reaction.** It describes *outer-sphere* transfer, in which D and A keep their own bonds. If a ligand forms a bridge between two metals, or a bond breaks with the transfer, the picture must be extended.
- **Expecting a perfectly symmetric curve.** In real molecules the inverted fall is usually gentler than the parabola says. The excess energy can go directly into fast molecular vibrations, which are quantised and are not described by the classical coordinate $x$.
- **Forgetting the encounter.** $k_\text{ET}$ refers to D and A already in place. For free partners the approach, and the work of bringing charges together, must be added.

## Connections

The theory applies the barrier of [transition state theory](../chemical-kinetics/transition-state-theory.md) to a reaction in which the barrier can be calculated. Electron transfer is one mechanism of *excited-state quenching*, and the inverted region helps to explain how *photosynthesis* keeps separated charges from recombining at once: the wasteful return is so favourable that it is slow. The dependence of the barrier on $\Delta_rG^\circ$ reappears in *electrode kinetics*, where a voltage changes the driving force. The upper limit set by the approach of free partners is treated in *diffusion-controlled reactions*.

---
id: physical-chemistry/chemical-kinetics/diffusion-controlled-reactions
title: "Diffusion-controlled reactions"
summary: "The upper limit to the rate of reactions in solution set by the encounter of reactants, and the Smoluchowski rate constant."
prerequisites: [physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms]
tags: [chemical-kinetics, diffusion, solution-kinetics, smoluchowski, viscosity]
aliases: ["Reazioni controllate dalla diffusione", "Equazione di Smoluchowski", "Limite diffusivo"]
references:
  - title: "Diffusion-controlled reaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Diffusion-controlled_reaction"
    license: "CC-BY-SA-4.0"
    note: "Flux of B into a sphere around A with Fick's law and Stokes-Einstein; viscosities of water and hexadecane; tabulated limits agree with 8RT/3 eta computed here."
  - title: "Chemistry 2e, Properties of Liquids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68764/index.cnxml"
    license: "CC-BY-4.0"
    note: "Viscosity of water at 20 °C and 60 °C, used for the apparent activation energy."
  - title: "Self-ionization of water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Self-ionization_of_water"
    license: "CC-BY-SA-4.0"
    note: "Rate constant of the recombination of hydronium and hydroxide ions, 1.3e11 L/(mol s)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Some pairs of particles react the first time they touch. Two radicals pair their electrons, a proton jumps to a base, an excited molecule gives up its energy. There is no barrier worth mentioning, and one might expect such reactions to be infinitely fast. In solution they are not, because the partners must first find each other in a crowd of solvent molecules.

In a gas a molecule flies freely between collisions. In a liquid it is always in contact with neighbours, and moves by small random steps. Two reactants far apart need many steps to meet, and that takes time. This time sets an upper limit to the rate of any reaction between two dissolved partners. A reaction that runs at the limit is **diffusion-controlled**; one held back by its own barrier is **activation-controlled**.

The same solvent that delays the meeting also prolongs it. Once side by side, the two partners are held in a *cage* of solvent molecules and collide many times before they separate. Such a stay is called an **encounter**. A reaction with a high barrier has many attempts in each encounter, and still mostly fails.

## The Smoluchowski rate constant

Marian Smoluchowski calculated the limit early in the twentieth century. Follow one particle A, and look at the B particles around it. Assume that both are spheres, that they do not attract or repel each other at a distance, and that they react as soon as their centres are at the distance $R$, the **reaction radius**, about the sum of the two radii.

**1. Flux.** Let $c(r)$ be the number of B per unit volume at distance $r$ from A. B diffuses from where it is abundant to where it is scarce. By *Fick's law* the number crossing a unit area per second, inwards, is $D\,\dd c/\dd r$. Here $D = D_\text{A}+D_\text{B}$, in $\mathrm{m^2/s}$, is the sum of the two diffusion coefficients, because A moves too, and only the relative motion matters.

**2. Steady state.** After a very short time the profile around A stops changing. Then the same number $J$ of B particles crosses every sphere around A per second:

$$
J = 4\pi r^2 D\,\frac{\dd c}{\dd r}
\qquad\Rightarrow\qquad
\frac{\dd c}{\dd r} = \frac{J}{4\pi D}\,\frac1{r^2}
$$

**3. Integration.** Far away $c$ has the bulk value $c_\infty$. Integrating from $r$ to infinity,

$$
c(r) = c_\infty-\frac{J}{4\pi Dr}
$$

**4. Condition at contact.** If every contact reacts, no B can survive at $r = R$, so $c(R) = 0$ and

$$
J = 4\pi DR\,c_\infty, \qquad c(r) = c_\infty\left(1-\frac Rr\right)
$$

The rate per unit volume is $J$ times the concentration of A. Changing from numbers of particles to moles brings in the Avogadro constant $N_\text{A}$, and the **diffusion-limited rate constant** is

$$
k_D = 4\pi DR\,N_\text{A}
$$

*Units:* $\mathrm{(m^2/s)\times m\times mol^{-1} = m^3\,mol^{-1}\,s^{-1}}$. Multiply by $1000$ to have $\mathrm{L\,mol^{-1}\,s^{-1}}$.

It is remarkable that $R$ appears to the first power and not squared. In a gas the target counts through its area. In a liquid a larger target also has a gentler concentration slope around it, and one power is lost.

## An estimate from the viscosity alone

A sphere of radius $a$ in a liquid of viscosity $\eta$ (in $\mathrm{Pa\,s}$) has, by the *Stokes-Einstein relation*, $D = k_\text{B}T/6\pi\eta a$, with $k_\text{B}$ the Boltzmann constant. For two spheres of equal radius, $D = 2k_\text{B}T/6\pi\eta a$ and $R = 2a$. The radius cancels:

$$
k_D = 4\pi N_\text{A}\cdot\frac{2k_\text{B}T}{6\pi\eta a}\cdot2a = \frac{8RT}{3\eta}
$$

In this last formula $R = 8.314\unit{J\,mol^{-1}\,K^{-1}}$ is the gas constant, not the reaction radius. Small molecules move faster but are smaller targets, and the two effects compensate.

**Worked example.** Water at $25\,^\circ\mathrm{C}$ has $\eta = 0.89\times10^{-3}\unit{Pa\,s}$:

$$
k_D = \frac{8\times8.314\times298.15}{3\times0.89\times10^{-3}}\unit{m^3\,mol^{-1}\,s^{-1}} = 7.4\times10^{6}\unit{m^3\,mol^{-1}\,s^{-1}} = 7.4\times10^{9}\unit{L\,mol^{-1}\,s^{-1}}
$$

In hexadecane, with $\eta = 3.34\times10^{-3}\unit{Pa\,s}$, it is $2.0\times10^{9}\unit{L\,mol^{-1}\,s^{-1}}$. Limits between $10^9$ and $10^{10}$ are typical of ordinary solvents.

What does this mean in time? If B is in excess at $1.0\times10^{-3}\unit{mol/L}$, A disappears with the constant $k_D[\mathrm{B}] = 7.4\times10^6\unit{s^{-1}}$ and a half-life of $\ln2/(7.4\times10^6) = 93\unit{ns}$. No mixing apparatus is that fast, and such reactions are studied with flashes of light or temperature jumps.

## When contact is not enough

Suppose now that a pair in contact reacts only with a finite rate constant $k_\text{a}$, the value that would be measured if diffusion were infinitely fast. The number of B consumed per second by one A is $J = k_\text{a}\,c(R)/N_\text{A}$. Step 3 at $r=R$ gives $c(R) = c_\infty-J N_\text{A}/k_D$. Eliminating $c(R)$, and calling $k$ the observed constant, so that $J = k\,c_\infty/N_\text{A}$,

$$
\frac1k = \frac1{k_\text{a}}+\frac1{k_D},
\qquad
k = \frac{k_\text{a}k_D}{k_\text{a}+k_D}
$$

The two steps, meeting and reacting, add like resistances in series. For $k_\text{a}\gg k_D$ the result is $k_D$: diffusion control. For $k_\text{a}\ll k_D$ it is $k_\text{a}$, and diffusion does not matter. If the two are equal, $k$ is half of each.

![Left: steady concentration of B around a particle A, against distance in units of the reaction radius. When every contact reacts (solid) B is depleted near A down to zero; when the reaction is slow (dotted) the concentration is almost uniform. Right: observed rate constant against the intrinsic one, on logarithmic scales; the curves leave the line k = k_a and level off at the diffusion limit, higher in water than in the more viscous hexadecane.](../../../figures/physical-chemistry/chemical-kinetics/diffusion-profile-and-crossover.svg)

## Charged reactants

Ions feel each other before they touch. Opposite charges are drawn together, like charges are held apart, and the constant is multiplied by a factor $f$. For ions of charge numbers $z_\text{A}$ and $z_\text{B}$ in a very dilute solution, adding the drift in the Coulomb field to the diffusion gives

$$
f = \frac{y}{e^y-1}, \qquad y = \frac{z_\text{A}z_\text{B}\,\ell}{R}, \qquad \ell = \frac{e^2}{4\pi\varepsilon_0\varepsilon_\text{r}k_\text{B}T}
$$

In the first formula $e$ is the base of natural logarithms; in the last one it is the elementary charge. The length $\ell$, where the electrical energy of two unit charges equals $k_\text{B}T$, is $0.71\unit{nm}$ in water at $25\,^\circ\mathrm{C}$. For $R = 0.5\unit{nm}$ the factor is $1.9$ for charges $+1$ and $-1$ and $0.45$ for two equal unit charges. For $y\to0$ it tends to $1$, as it should.

**Comparison with experiment.** For $\mathrm{H_3O^+ + OH^- \rightarrow 2\,H_2O}$ the measured constant is about $1.3\times10^{11}\unit{L\,mol^{-1}\,s^{-1}}$, much larger than the estimate above. The formula for spheres does not suit these ions: in water they move by passing protons from molecule to molecule, with $D$ of about $9.3\times10^{-9}$ and $5.3\times10^{-9}\unit{m^2/s}$. With $f$ included, the measured value requires $R\approx0.76\unit{nm}$. This is more than the contact distance, as if the proton made the last jumps along a chain of water molecules.

## Recognising diffusion control

- The constant is near $10^{9}$ to $10^{10}\unit{L\,mol^{-1}\,s^{-1}}$, and similar for partners of very different chemistry.
- It falls when the solvent is made more viscous, roughly as $1/\eta$.
- It rises only gently with temperature. Between $20$ and $60\,^\circ\mathrm{C}$ the viscosity of water falls from $1.00$ to $0.47\unit{mPa\,s}$, so $T/\eta$ grows $2.4$ times. In the Arrhenius equation this looks like an activation energy of about $18\unit{kJ/mol}$. It belongs to the flow of the solvent and not to the breaking of bonds.

## Common mistakes and limits

- **"Diffusion-controlled" means slow.** For a bimolecular step it means as fast as the solvent permits.
- **Comparing a first-order constant with $k_D$.** The limit concerns two partners that must meet. A unimolecular step can have a constant above $10^{12}\unit{s^{-1}}$.
- **Confusing it with poor mixing.** Stirring brings together large portions of liquid. It does not shorten the last nanometres, so it does not change $k_D$ for two solutes. For a reaction at a solid surface, where a layer of liquid must be crossed, stirring does matter.
- **Trusting $8RT/3\eta$ to better than a factor of about two.** Molecules are not spheres, a small molecule slips between large ones more easily than Stokes-Einstein predicts, and partners that react only at one spot meet the wrong way round in many encounters.
- **Using the steady state at very short times.** Pairs that happen to be close at the start react at once, so for the first nanosecond or so the rate is higher than $k_D$ predicts.

## Connections

An encounter followed by reaction is a two-step [mechanism](elementary-reactions-and-mechanisms.md), and the sum of reciprocals is what the *steady-state approximation* gives for it. The gas counterpart is *collision theory*. The limit calculated here fixes the largest quenching constant in *excited-state quenching*, hides the inverted region of *Marcus theory of electron transfer* for free partners, and is the standard against which the efficiency of an enzyme is judged in *Michaelis-Menten kinetics*.

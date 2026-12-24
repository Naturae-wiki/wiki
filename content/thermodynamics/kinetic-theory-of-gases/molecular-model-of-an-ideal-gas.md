---
id: thermodynamics/kinetic-theory-of-gases/molecular-model-of-an-ideal-gas
title: "Molecular model of an ideal gas"
summary: "The assumptions of kinetic theory: point molecules, elastic collisions, random motion."
prerequisites: [thermodynamics/temperature-and-heat/ideal-gas-law, mechanics/newtonian-dynamics/collisions]
tags: [kinetic-theory, ideal-gas]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, sections \"Microscopic Description of an Ideal Gas\" and \"Evidence for the kinetic theory\"."
  - title: "Kinetic theory of gases"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kinetic_theory_of_gases"
    license: "CC-BY-SA-4.0"
    note: "The list of assumptions of the dilute ideal gas and the history of Brownian motion theory."
aliases: [modello molecolare del gas ideale, modello cinetico del gas perfetto]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A litre of air holds more molecules than there are grains of sand on many beaches, and nobody can follow even one of them for long. Yet its pressure and temperature obey one short equation, the [ideal gas law](../temperature-and-heat/ideal-gas-law.md). The **kinetic theory of gases** explains why: it replaces the gas by a simple mechanical model, applies Newton's laws to the molecules and averages over their enormous number. The picture to keep in mind is a large, almost empty hall with a few tiny, very fast balls in it, flying straight, seldom meeting, and bouncing off the walls without losing energy. This page states the model, tests each assumption against real numbers for air, and says when it breaks down.

## The assumptions

The **molecular model of an ideal gas** rests on five statements.

1. The gas consists of a very large number $N$ of identical molecules, each of mass $m$ (in $\mathrm{kg}$), moving according to Newton's laws.
2. The molecules are points: their size $d$ is negligible compared with the distance between them.
3. They exert no force on each other except during collisions, which are very brief. Between collisions each one moves in a straight line at constant velocity.
4. Collisions, with each other and with the walls, are **elastic**: they conserve the total kinetic energy as well as momentum (see [collisions](../../mechanics/newtonian-dynamics/collisions.md)).
5. The gas is in equilibrium. Molecules are spread evenly through the volume $V$, all directions of motion are equally likely, and the distribution of velocities does not change with time.

The key quantity is the **number density** $n = N/V$, in $\mathrm{m^{-3}}$. (Elsewhere $n$ often means the number of moles; on these pages the text says which is meant.) With Boltzmann's constant $k_\text{B} = 1.381\times10^{-23}\unit{J/K}$, the ideal gas law $pV = Nk_\text{B}T$ gives it directly:

$$
n = \frac{p}{k_\text{B}T} .
$$

The fifth assumption concerns the crowd, not the individual. One molecule changes velocity at every collision; what stays fixed is the fraction of molecules having any given velocity.

## Worked example: how empty is air?

Take air at $T = 293\unit{K}$ and $p = 1.013\times10^5\unit{Pa}$, and treat its molecules as spheres of diameter $d = 0.37\unit{nm}$.

**Number and spacing.** The density is $n = 1.013\times10^5/(1.381\times10^{-23}\times293) = 2.50\times10^{25}\unit{m^{-3}}$. If each molecule had its own cube of volume $1/n$, the side of the cube, which is the typical spacing, would be

$$
s = n^{-1/3} = 3.4\unit{nm} \approx 9\,d .
$$

**Occupied volume.** The fraction of space filled by the molecules themselves is

$$
\phi = n\,\frac{\pi d^3}{6} = 6.6\times10^{-4},
$$

less than a tenth of one per cent.

**Time spent colliding.** The average flight between collisions, the [mean free path](mean-free-path-of-gas-molecules.md), is $\lambda \approx 66\unit{nm}$, about $180$ diameters. A collision lasts roughly the time needed to cross one diameter, so a molecule spends a fraction of about $d/\lambda \approx 1/180$ of its time in contact with others.

**Gravity.** With a mean speed of $463\unit{m/s}$ a flight lasts $\lambda/\bar v = 1.4\times10^{-10}\unit{s}$. In that time gravity bends the path by $\frac12gt^2 \approx 10^{-19}\unit{m}$, far less than the size of a nucleus. The straight-line flights of assumption 3 are safe.

![Left: air at 20 °C and 1 atm drawn to scale, with about 15 molecules in a slab 16 nm wide and as thick as the mean spacing. Right: liquid nitrogen at the same scale, where the molecules touch, and a logarithmic ruler with the three lengths of the model: diameter 0.37 nm, spacing 3.4 nm, mean free path 66 nm. Each is at least nine times the one before.](../../../figures/thermodynamics/kinetic-theory-of-gases/gas-scales.svg)

The figure shows this to scale. The model works because three lengths are well separated: $d \ll s \ll \lambda$. The spacing is much smaller than the free path because a molecule is a small target, and usually slips past its neighbours.

## Why averages are enough

Following $10^{25}$ molecules is impossible, but it is also unnecessary, because fluctuations become invisible when $N$ is large. Consider a small region that holds a fraction $q$ of the total volume. Each molecule is inside it with probability $q$, independently of the others. Let $x_i$ be $1$ if molecule $i$ is inside and $0$ if not. Its mean is $q$ and its variance is $q - q^2 = q(1-q)$. For independent variables means and variances add, so the number inside, $N_q = \sum_i x_i$, has

$$
\overline{N_q} = Nq, \qquad \sigma^2 = Nq(1-q) \approx Nq \quad (q \ll 1),
$$

and its relative fluctuation is

$$
\frac{\sigma}{\overline{N_q}} \approx \frac{1}{\sqrt{\overline{N_q}}} .
$$

One cubic centimetre of room air contains $2.5\times10^{19}$ molecules, so its density fluctuates by about two parts in $10^{10}$: no ordinary instrument would notice. A cube of side $10\unit{nm}$ contains only $25$, and there the fluctuation is $20\,\%$. Pressure and density are therefore sharp quantities for a laboratory sample, but lose their meaning on the scale of a few molecules.

## Evidence that the picture is real

- **Brownian motion.** Small grains suspended in a fluid jiggle without end, as Robert Brown described in 1827. Einstein explained the motion in 1905 as the effect of irregular molecular impacts. Perrin's measurements, from 1908, confirmed the theory, gave a value for Avogadro's number, and convinced most of the remaining sceptics that atoms exist.
- **Effusion.** Gases leak through a tiny hole at a rate proportional to $1/\sqrt m$ at equal pressure and temperature (*Graham's law*), as expected if light molecules move faster.
- **Heat capacities.** Monatomic gases have $C_V = \frac32R$ per mole, the value that follows if their energy is only that of flight ([equipartition](equipartition-of-energy.md)).
- **Molecular beams.** Speeds measured directly on molecules leaving an oven follow the predicted [distribution of speeds](distribution-of-molecular-speeds.md).

## Limits of the model

The assumptions can be checked by asking when the numbers above stop being small. At fixed temperature $\phi$ is proportional to $p$. At $100\unit{atm}$ it would be about $7\,\%$, and neither the volume of the molecules nor their attraction can then be ignored: this is the domain of [real gases](../thermodynamic-phase-transitions/real-gases.md) and the [van der Waals equation](../thermodynamic-phase-transitions/van-der-waals-equation.md). In the opposite limit, $p \to 0$, $\phi \to 0$ and $s/d \to \infty$, and every gas approaches ideal behaviour. This is why the ideal gas law is a universal low-density law.

Attraction also matters at low temperature even at modest density, since slow molecules can be held together: the gas condenses, which the model can never do. Finally, the motion is treated classically. That is excellent for the flight of ordinary molecules at room temperature, but it fails for their internal rotations and vibrations, which quantum mechanics can freeze.

## Common mistakes

- **"Ideal molecules never collide."** They do. Collisions are what brings the gas to equilibrium; the model only requires them to be brief, so that almost all the energy is kinetic at any moment.
- **"All molecules have the same speed."** Even if they started that way, collisions would soon spread the speeds out.
- **"The space between molecules is filled with air."** Air *is* the molecules; between them there is nothing.
- **"Elastic means that each molecule keeps its energy."** Only the total is conserved in a collision. One molecule can gain what the other loses.

## Connections

The model turns into predictions on the next pages. Impacts on the walls give the [pressure](pressure-from-molecular-motion.md); comparing that with the ideal gas law gives the meaning of [temperature](temperature-and-molecular-kinetic-energy.md). Restoring the molecular size leads to the [mean free path](mean-free-path-of-gas-molecules.md), and from there to viscosity, diffusion and heat conduction.

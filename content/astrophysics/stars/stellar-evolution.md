---
id: astrophysics/stars/stellar-evolution
title: Stellar evolution
summary: The life cycle of stars from formation through main sequence and giant phases to their final remnants, depending on mass.
prerequisites: [astrophysics/stars/stellar-nucleosynthesis, astrophysics/stars/hertzsprung-russell-diagram]
tags: [stars, stellar-evolution, red-giants, degeneracy, supernovae, stellar-remnants]
aliases: [evoluzione stellare, ciclo vitale delle stelle]
references:
  - title: Stellar evolution
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stellar_evolution
    license: CC-BY-SA-4.0
    note: Checked the mass limits (0.08, 0.5, 8, 10, 40 solar masses), red dwarf lifetimes, helium flash range, sequence of giant phases, iron core mass and remnant masses.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

No one has ever watched a star grow old. The changes take millions or billions of years, and what we have is a snapshot: a sky full of stars of all ages. **Stellar evolution** arranges that snapshot into life stories. One idea runs through all of them. A star shines, so it loses energy, and gravity is always ready to pay the bill by squeezing the star. Nuclear fuel only postpones the payment. Each time a fuel runs out the core contracts, and one of two things happens: it heats up until the ashes of the last fire become the next fuel, or its electrons become degenerate and hold it up cold, for ever. Which of the two occurs depends on the mass, and this is why mass decides a star's destiny.

## Contraction: heating up or freezing out

The virial theorem of [stellar structure](stellar-structure.md) says that a ball of ideal gas that loses energy contracts and gets *hotter*. Let us find out how hot it can get.

Consider a ball of mass $M$ in hydrostatic equilibrium. Dimensional analysis fixes the central pressure in terms of $M$, the central density $\rho$ and the gravitational constant $G$. Pressure goes as $GM^2/R^4$, and $R\propto(M/\rho)^{1/3}$, so

$$
P_\text{needed} = c_1\,G\,M^{2/3}\rho^{4/3} .
$$

The number $c_1$ depends weakly on how the mass is distributed. We assume a structure with $P\propto\rho^{5/3}$ (a polytrope of index 1.5, suitable for convective or degenerate balls), for which $c_1 = 0.478$.

Two things supply the pressure: the ideal gas, and the electrons, which resist being packed even at zero temperature. As an approximation, add the two:

$$
P_\text{supplied} = \frac{\rho k_BT}{\mu m_\text u}+K\rho^{5/3},\qquad
K = \frac{(3\pi^2)^{2/3}}{5}\,\frac{\hbar^2}{m_e(\mu_em_\text u)^{5/3}} .
$$

Here $k_B$ is Boltzmann's constant, $m_\text u$ the atomic mass unit, $m_e$ the electron mass, $\mu$ the mean mass per particle and $\mu_e$ the mass per electron, both in units of $m_\text u$. The second term is the non-relativistic pressure used for [white dwarfs](../compact-objects/white-dwarfs.md). Setting the two pressures equal and dividing by $\rho$,

$$
\frac{k_BT}{\mu m_\text u} = c_1GM^{2/3}\rho^{1/3}-K\rho^{2/3} .
$$

At low density the first term wins, and $T\propto\rho^{1/3}$: contraction heats. At high density the second takes over and the ball *cools* as it is squeezed. In between lies a maximum. Call $x = \rho^{1/3}$; the derivative of $c_1GM^{2/3}x-Kx^2$ vanishes at $x = c_1GM^{2/3}/2K$, and there

$$
k_BT_\text{max} = \mu m_\text u\,\frac{c_1^2G^2}{4K}\,M^{4/3} .
$$

This is the central result. **Every mass has a highest temperature it can reach by contraction, and it grows as $M^{4/3}$.** A fuel that needs more than $T_\text{max}$ never ignites.

![Central temperature of a contracting ball of gas against its central density, both on logarithmic scales, for the masses written on the curves in solar units. Left: gas rich in hydrogen. Right: pure helium. Time runs from left to right. Heavy balls cross the ignition line; light ones turn over because of electron degeneracy and cool without ever lighting the fuel](../../../figures/astrophysics/stars/contraction-and-ignition.svg)

**Example: the smallest star.** For gas of solar composition, $\mu = 0.61$ and $\mu_e = 1.17$, so $K = 7.7\times10^6$ in SI units. With $M = 0.08\,M_\odot = 1.59\times10^{29}\unit{kg}$ the formula gives $T_\text{max} = 2.1\times10^6\unit K$. Sustained hydrogen burning in small stars needs about 3 million kelvins, which the formula reaches at $0.105\,M_\odot$. Detailed models give roughly $0.08\,M_\odot$. Lighter objects are **brown dwarfs**, which glow for a while and fade.

**Example: lighting helium.** For pure helium, $\mu = 4/3$ and $\mu_e = 2$, a temperature of $10^8\unit K$ requires a mass of $0.42\,M_\odot$ (the curves in the figure, which use the relativistic formula for the electron pressure, give $0.40$). This is why a star of less than about half the Sun's mass never burns helium.

**Checks.** The product $c_1GM^{2/3}\rho^{1/3}$ has the units of $GM/R$, energy per unit mass, like $k_BT/m_\text u$. If $\hbar\to0$, then $K\to0$ and $T_\text{max}\to\infty$: without quantum mechanics every ball of gas would ignite everything. At $T = 0$ the balance gives $\rho\propto M^2$, hence $R\propto M^{-1/3}$, the white dwarf relation. When the electrons become relativistic their pressure grows only as $\rho^{4/3}$, no faster than the pressure needed. Above the Chandrasekhar mass, $1.4\,M_\odot$, there is then no maximum at all, and such a core can go on heating to the last fuel.

## Birth and the main sequence

A star begins as a contracting **protostar**, which shines on gravitational energy for a time $t_\text{KH}\sim GM^2/RL$, tens of millions of years for the Sun. When hydrogen burning replaces all the energy lost, contraction stops and the star has arrived on the main sequence.

There it stays for about nine tenths of its nuclear life. In solar units the [estimate](hertzsprung-russell-diagram.md) $t_\text{MS}\approx10^{10}\unit{yr}\times M^{-2.5}$ gives 1.8 billion years for $2\,M_\odot$ and about 30 million for $10\,M_\odot$. A red dwarf of $0.1\,M_\odot$, whose gas is mixed by convection from centre to surface and which can therefore use nearly all its hydrogen, may last some $10^{13}$ years, far longer than the present age of the universe.

The star is not quite constant. Four hydrogen nuclei and four electrons (8 particles) become one helium nucleus and two electrons (3 particles). Fewer particles supply less pressure at a given temperature, so the core slowly contracts and heats, and the luminosity creeps up.

## The Sun's future

**Red giant.** When hydrogen is exhausted at the centre, it goes on burning in a shell around an inert helium core. The core contracts, while the envelope swells and cools. A simple single cause for the swelling is hard to give, but every detailed model shows it. The star crosses the Hertzsprung–Russell diagram to the right as a *subgiant*. Then, with a deep convective envelope that cannot get much cooler than about $3000$ to $4000\unit K$, it climbs almost vertically: the **red-giant branch**.

**Helium flash.** In a star like the Sun the core is degenerate and follows the falling side of a curve in the figure, but the shell keeps adding helium and heating it. When the core reaches nearly half a solar mass, helium ignites at about $10^8\unit K$. Degenerate pressure hardly depends on temperature, so the heated gas does not expand, the safety valve is missing, and burning runs away until the heat lifts the degeneracy. The flash is hidden: its energy goes into expanding the core. In stars above about $2\,M_\odot$ the core is not degenerate and helium starts quietly.

**Quiet helium burning.** The star is now smaller and less luminous than at the top of the giant branch, and burns helium in the core and hydrogen in a shell. *How long can this last?* Take a core of $0.47\,M_\odot = 9.3\times10^{29}\unit{kg}$. Helium gives $5.8\times10^{13}\unit{J/kg}$ if it all becomes carbon, $8.7\times10^{13}$ if it all becomes oxygen; take $7.3\times10^{13}$. That is $6.8\times10^{43}\unit J$. If helium supplied all of an assumed luminosity of $50\,L_\odot = 1.9\times10^{28}\unit W$, it would last $3.5\times10^{15}\unit s$, about 110 million years. This is about 1 percent of the main-sequence life, and the order of magnitude found in models. Horizontal-branch and *red clump* stars are in this stage.

**Asymptotic giant branch.** With a core of carbon and oxygen, and two burning shells, the star climbs a second time. The helium shell burns in pulses, material from the interior is dredged up, and a slow, dense wind strips the envelope.

**White dwarf.** The exposed core, hot enough to make the expelled gas fluoresce as a **planetary nebula**, has about $0.6\,M_\odot$. It is degenerate, too light to ignite carbon, and only cools.

## Massive stars

Above about $8\,M_\odot$ the carbon also ignites. In stars of about ten solar masses and more, the sequence of [nuclear burning stages](stellar-nucleosynthesis.md) runs on to iron, each quicker than the last, while the star is seen as a supergiant. Iron yields no energy by fusion. The inert core grows to roughly the Chandrasekhar mass and then collapses.

**Energy of the collapse.** A core of $M = 1.4\,M_\odot = 2.78\times10^{30}\unit{kg}$ that falls from a radius of about $1500\unit{km}$ to $12\unit{km}$ releases, in the uniform-sphere estimate,

$$
\Delta E\approx\frac35GM^2\left(\frac1{R_\text{f}}-\frac1{R_\text{i}}\right)
= \left(2.59\times10^{46}-0.02\times10^{46}\right)\unit J\approx2.6\times10^{46}\unit J .
$$

The matter thrown out by a typical supernova carries about $10^{44}\unit J$, less than 1 percent of this. Nearly all the rest escapes as neutrinos. The explosion is a small leak from the collapse. How the energy is passed to the envelope is still being worked out with simulations.

| Initial mass (solar masses) | Last fuel burned | Remnant |
|---|---|---|
| below 0.08 | no sustained hydrogen burning | brown dwarf |
| 0.08 to 0.5 | hydrogen | helium white dwarf (expected; none has had time to form from a single star) |
| 0.5 to about 8 | helium | carbon–oxygen white dwarf |
| about 8 to 10 | carbon | oxygen–neon white dwarf or neutron star |
| above about 10 | silicon | neutron star or black hole |

The boundaries are approximate and depend on composition, rotation and mass loss. The line between neutron stars and black holes is not a single value of the initial mass. Beyond roughly $40\,M_\odot$ winds may blow away the whole hydrogen envelope before the end.

## Common mistakes and limits

- **"The star runs out of hydrogen."** Only the core does. A star like the Sun leaves the main sequence with most of its hydrogen unburnt.
- **"Bigger stars live longer because they have more fuel."** They spend it much faster.
- **"The red giant is hotter because it burns harder."** Its surface is cooler; it is luminous because it is huge.
- **"The Sun will explode."** It is far too light for core collapse.
- **Planetary nebulae have nothing to do with planets.** The name comes from their look in small telescopes.
- **Limits of the maximum-temperature argument.** It adds two pressures that in reality merge smoothly, keeps the composition uniform and the mass fixed, and ignores shells. It gives thresholds to within some tens of percent, not evolutionary tracks.
- **Single stars only.** Many stars have close companions. Transfer of mass changes the story, and a white dwarf made to ignite its carbon can explode completely, as a *type Ia supernova*.

The evidence is in star clusters. Their stars share an age and differ in mass, and the point where the main sequence ends moves down with age exactly as these lifetimes require.

## Connections

The energy sources come from [stellar nucleosynthesis](stellar-nucleosynthesis.md) and the map from the [Hertzsprung–Russell diagram](hertzsprung-russell-diagram.md). The remnants have their own pages: [white dwarfs](../compact-objects/white-dwarfs.md), *neutron stars* and *astrophysical black holes*. The beginning of the story, how clouds contract into protostars, is told in *star formation*. The expelled gas, enriched in heavy elements, returns to the *interstellar medium* and enters the next generation.

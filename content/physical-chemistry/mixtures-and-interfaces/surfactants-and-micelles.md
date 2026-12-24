---
id: physical-chemistry/mixtures-and-interfaces/surfactants-and-micelles
title: "Surfactants and micelles"
summary: "Molecules with a polar and a nonpolar end, their adsorption at interfaces, the critical micelle concentration and how detergents work."
prerequisites: [general-chemistry/chemical-bonding/intermolecular-forces, general-chemistry/chemical-bonding/hydrogen-bonding]
tags: [surfactants, micelles, surface-tension, hydrophobic-effect, self-assembly, colloids]
aliases: [tensioattivi, micelle, concentrazione micellare critica]
references:
  - title: "Critical micelle concentration"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Critical_micelle_concentration"
    license: "CC-BY-SA-4.0"
    note: "Definition, values for sodium alkyl sulfates and a nonionic surfactant, surface tension nearly constant above the CMC, dependence on the method, Krafft temperature."
  - title: "Chemistry 2e, Colloids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68784/index.cnxml"
    license: "CC-BY-4.0"
    note: "Soaps as salts of fatty acids, detergents with sulfate or sulfonate heads, action on grease, insoluble calcium and magnesium soaps, emulsifying agents."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Oil and water do not mix, but there are molecules that belong to both worlds. One end is polar or charged and is at home in water; the other is a long hydrocarbon chain, at home in oil. Such a molecule is called **amphiphilic**. It cannot satisfy both ends inside either liquid, so it goes where the two meet. Because it gathers at surfaces and changes their properties it is a **surfactant**, short for *surface-active agent*.

When the surfaces are full, the molecules find another solution: a few dozen of them gather with their tails inside and their heads outside. This cluster is a **micelle**. These two habits, crowding at interfaces and assembling in the bulk, explain soap, detergents, foams and emulsions, and they are the starting point for understanding cell membranes.

## Structure and types

The nonpolar part, the **tail**, is typically a chain of 8 to 18 carbon atoms. The polar part, the **head**, gives the classification.

- **Anionic**: soaps, such as sodium stearate $\mathrm{C_{17}H_{35}CO_2^-\,Na^+}$, and detergents such as sodium dodecyl sulfate $\mathrm{C_{12}H_{25}OSO_3^-\,Na^+}$.
- **Cationic**: for example alkyltrimethylammonium salts, $\mathrm{C_{16}H_{33}N(CH_3)_3^+\,Br^-}$.
- **Nonionic**: the head is a polar group without charge, often a chain of $\mathrm{{-}OCH_2CH_2{-}}$ units that accept [hydrogen bonds](../../general-chemistry/chemical-bonding/hydrogen-bonding.md) from water.
- **Zwitterionic**: the head carries both a positive and a negative charge, as in many lipids.

## Why the tail avoids water

It is often said that oil and water repel each other. They do not: a hydrocarbon chain and water attract each other by [dispersion and induction](../../general-chemistry/chemical-bonding/intermolecular-forces.md). But water molecules attract one another much more strongly, through hydrogen bonds, and a chain can take no part in these. Around a small nonpolar group the water molecules can keep most of their hydrogen bonds, provided that they arrange themselves in a more restricted way. The price near room temperature is therefore mainly a loss of entropy of the *water*. When nonpolar groups come together, less water is in contact with them and part of it regains its freedom. This tendency is the **hydrophobic effect**.

It follows that micelles are not held together by special bonds between tails, and that their formation near room temperature is driven largely by entropy, though it looks like an increase of order.

## Surface tension and adsorption

Molecules at the surface of water lack neighbours on one side. Enlarging the surface costs work, and the work per unit area is the **surface tension** $\gamma$, in $\mathrm{J/m^2}$ or $\mathrm{N/m}$. For pure water it is $72\unit{mN/m}$ at $25\unit{^\circ C}$. A layer of surfactant replaces the contact between water and air with the milder contact between tails and air, and $\gamma$ falls.

How many molecules are at the surface can be deduced from this fall. Let the **surface excess** $\Gamma$ be the amount of surfactant adsorbed per unit area, in $\mathrm{mol/m^2}$. At constant temperature $T$, a change of the chemical potentials $\mu_i$ of the dissolved species changes the surface tension by

$$
\dd\gamma=-\sum_i\Gamma_i\,\dd\mu_i
$$

It is the counterpart for a surface of the Gibbs-Duhem relation: the more a substance gathers at the surface, the more $\gamma$ drops when that substance is made more available. For a dilute solute of concentration $c$, $\dd\mu=RT\,\dd\ln c$, where $R$ is the gas constant. A nonionic surfactant contributes one term. An ionic one, without added salt, brings its counterion, and both contribute equally. So

$$
\Gamma=-\frac{1}{\nu RT}\,\frac{\dd\gamma}{\dd\ln c}
$$

with $\nu=1$ in the first case and $\nu=2$ in the second. This is the **Gibbs adsorption isotherm**. Units: $\mathrm{(J/m^2)}/\mathrm{(J/mol)}=\mathrm{mol/m^2}$.

**Example.** Suppose that $\gamma$ of a solution of sodium dodecyl sulfate, without other salts, falls by $33\unit{mN/m}$ for a tenfold increase of $c$, as at the steepest point of the model curve in the figure. Since $\ln10=2.303$,

$$
\Gamma=\frac{0.033/2.303}{2\times8.314\times298}=2.9\times10^{-6}\unit{mol/m^2}
$$

The area per molecule is $1/(\Gamma N_\text{A})=0.57\unit{nm^2}$, with $N_\text{A}$ the Avogadro constant. This is the density of a layer about one molecule thick, measured without seeing a single molecule. The packing is not the closest possible: an upright chain covers only about $0.2\unit{nm^2}$, but the charged heads repel each other.

![Top: the dodecyl sulfate ion, with its twelve-carbon tail and charged head, and a schematic section of a micelle with heads outside and tails inside. Bottom left: model curve of surface tension against concentration, which stops falling at the critical micelle concentration, 8.3 mmol/L. Bottom right: calculated concentrations of free ions and of ions in micelles; beyond the critical concentration almost all the added surfactant forms micelles.](../../../figures/physical-chemistry/mixtures-and-interfaces/surfactant-structure-and-micelle-formation.svg)

## The critical micelle concentration

As surfactant is added, $\gamma$ falls and then, at a rather sharp concentration, stops falling. Other properties change their trend at nearly the same point: conductivity, scattering of light, ability to dissolve grease. This is the **critical micelle concentration** (CMC). Below it nearly all the surfactant in the bulk is present as single molecules; above it nearly all that is added goes into micelles.

The sharpness comes from the number of molecules that must cooperate. Treat the formation of a micelle of $N$ molecules S as an equilibrium:

$$
N\,\mathrm{S}\rightleftharpoons \mathrm{S}_N,\qquad [\mathrm{S}_N]=K\,[\mathrm{S}]^N
$$

With $N=60$, raising $[\mathrm{S}]$ by $10\%$ multiplies the number of micelles by $1.1^{60}\approx300$. While $[\mathrm{S}]$ is a little below the CMC there are practically no micelles; a little above, they would take up any amount. So $[\mathrm{S}]$ stays almost constant. The lower right panel of the figure is calculated from this equation, with the CMC at $8.3\unit{mmol/L}$. For a total of $20\unit{mmol/L}$, $8.9\unit{mmol/L}$ are free and $11.1\unit{mmol/L}$ are in micelles, which makes $11.1/60=0.18\unit{mmol/L}$ of micelles.

It also explains the flat part of the surface tension. The surface responds to the *free* molecules, and their concentration has stopped growing. The CMC is not a true phase transition, since $N$ is finite; the change is rapid but smooth, and different methods give slightly different values.

**Energy of transfer.** For a nonionic surfactant, a molecule in a large micelle is in equilibrium with a free one at the CMC. If $x_\text{CMC}$ is the CMC as a mole fraction, the standard Gibbs energy to move one mole from water into micelles is

$$
\Delta_\text{mic}G^\circ\approx RT\ln x_\text{CMC}
$$

Pentaethylene glycol monododecyl ether has a CMC of $6.5\times10^{-5}\unit{mol/L}$. One litre of water holds about $55.4\unit{mol}$, so $x_\text{CMC}=1.17\times10^{-6}$ and $\Delta_\text{mic}G^\circ=-33.9\unit{kJ/mol}$ at $25\unit{^\circ C}$.

## What sets the CMC

- **Length of the tail.** For sodium alkyl sulfates with $8$, $12$ and $14$ carbon atoms the CMC is about $130$, $8.3$ and $2.1\unit{mmol/L}$. From 8 to 12 it falls by a factor of $15.7$, that is $15.7^{1/4}=2.0$ for each $\mathrm{CH_2}$ group; from 12 to 14 the factor per group is again $2.0$. Every carbon adds the same amount of contact with water to be avoided.
- **Charge of the head.** Charged heads repel each other when crowded together. The nonionic surfactant above has a tail of the same length as dodecyl sulfate and a CMC more than a hundred times lower.
- **Salt.** Added ions screen the repulsion between charged heads and lower the CMC of ionic surfactants.
- **Temperature.** An ionic surfactant forms micelles only above a certain temperature, the **Krafft temperature**. Below it, the solubility is lower than the CMC and crystals separate instead.

## Why micelles have a definite size

The tails must fill the interior without leaving holes, and no tail can be longer than its stretched length $\ell$. Take a spherical core of radius $R_\text{c}$, and let $v$ be the volume of a tail and $a$ the area that each head occupies at the surface. The number of molecules, counted by volume and by area, is

$$
N=\frac{\tfrac43\pi R_\text{c}^3}{v}=\frac{4\pi R_\text{c}^2}{a}\quad\Rightarrow\quad \frac va=\frac{R_\text{c}}3\le\frac{\ell}{3}
$$

So spheres require $v/(a\ell)\le\tfrac13$: a large head and a single tail. For a tail of twelve carbon atoms, common estimates are $v\approx0.35\unit{nm^3}$ and $\ell\approx1.67\unit{nm}$. The largest sphere then holds $N=\tfrac43\pi(1.67)^3/0.35\approx56$ molecules, close to the value of about 60 usually found for dodecyl sulfate.

The same argument for a cylinder gives $v/(a\ell)\le\tfrac12$ and for a flat double layer $v/(a\ell)\le1$. Molecules with **two** tails have about twice the volume $v$ for the same $\ell$, and prefer double layers. That is why the lipids of cell membranes form sheets and not spherical micelles.

## How a detergent works

1. **Wetting.** By lowering the surface tension, the surfactant lets water spread on greasy fibres and enter between them.
2. **Loosening.** The tails enter the grease and the heads stay in the water. The tension between grease and water falls, and less work is needed to break the film into drops.
3. **Suspension.** Each drop is coated with heads. If they are charged, the drops repel each other and do not join again: an emulsion is formed and rinsed away. Small amounts of grease also dissolve inside micelles.

Soaps have a weakness. In hard water, calcium and magnesium ions precipitate them as scum:

$$
\mathrm{Ca^{2+}(aq) + 2\,C_{17}H_{35}CO_2^-(aq) \rightarrow Ca(C_{17}H_{35}CO_2)_2(s)}
$$

In acid, the carboxylate becomes a poorly soluble fatty acid. The calcium salts of sulfate and sulfonate detergents are much more soluble, so these work in hard water.

## Common mistakes and limits

- **"Above the CMC there are only micelles."** The free molecules remain, at about the CMC, and exchange continuously with the micelles.
- **Imagining rigid spokes.** In the usual drawing the tails point to the centre like spokes. In reality the core is disordered, like a droplet of liquid hydrocarbon, and the surface is rough.
- **"More detergent always cleans better."** Above the CMC the surface tension hardly changes. More surfactant only adds capacity to hold grease.
- **Using $\nu=1$ for every surfactant.** For an ionic one without added salt the area per molecule would come out half as large as it is.
- **Taking the simple equilibrium literally.** Real micelles have a distribution of sizes. In ionic ones many counterions are bound to the surface, and the concentration of free surfactant ions can even decrease above the CMC.

## Connections

The page rests on [intermolecular forces](../../general-chemistry/chemical-bonding/intermolecular-forces.md) and [hydrogen bonding](../../general-chemistry/chemical-bonding/hydrogen-bonding.md). Fatty acids, their salts and the double layers of two-tailed molecules are continued in *lipids*. The hydrophobic effect returns in *protein folding*. Adsorption on solids, where the surface has fixed sites, is described in *adsorption isotherms*, and the charged surface of an ionic micelle or a coated drop in the *electrical double layer*.

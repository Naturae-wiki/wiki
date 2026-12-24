---
id: inorganic-chemistry/industrial-inorganic-chemistry/ammonia-synthesis
title: "Ammonia synthesis"
summary: "The Haber-Bosch process as a compromise between equilibrium and rate, with its iron catalyst, its energy use and its role in agriculture."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/le-chateliers-principle, physical-chemistry/mixtures-and-interfaces/heterogeneous-catalysis]
tags: [industrial-chemistry, ammonia, chemical-equilibrium, heterogeneous-catalysis, nitrogen-fixation]
aliases: [sintesi dell'ammoniaca, processo Haber-Bosch]
references:
  - title: "Chemistry 2e, Shifting Equilibria: Le Châtelier's Principle"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68799/index.cnxml"
    license: "CC-BY-4.0"
    note: "Role of pressure (about 150 to 250 atm), temperature (400 to 500 °C), catalyst and removal of ammonia."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation and entropies at 25 °C from which the equilibrium curves and the methane balance were computed."
  - title: "An Efficient Technique for Ammonia Capture in the Haber–Bosch Process Loop—Membrane-Assisted Gas Absorption"
    author: "Anton N. Petukhov, Artem A. Atlaskin, Kirill A. Smorodin, and others"
    url: "https://doi.org/10.3390/polym14112214"
    license: "CC-BY-4.0"
    note: "World capacity of about 236 million tonnes in 2021, hydrogen from hydrocarbons, recycling of uncaptured ammonia lowers the yield."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Air is an ocean of nitrogen, and yet crops often starve for it. Plants cannot use the molecule $\mathrm{N_2}$; they need nitrogen already bound to hydrogen or oxygen. Early in the twentieth century Fritz Haber showed how to combine nitrogen and hydrogen directly, and Carl Bosch turned the reaction into an industry:

$$
\mathrm{N_2(g) + 3\,H_2(g) \rightleftharpoons 2\,NH_3(g)}\qquad \Delta_rH^\circ = -91.8\unit{kJ/mol}\ \text{at } 25\unit{^\circ C}
$$

The equation is short; the difficulty is a conflict. Low temperature gives a good equilibrium and no speed. High temperature gives speed and hardly any ammonia. The process is a negotiated peace between the two, with a catalyst as mediator, pressure as an ally, and a recycle loop to make up for what is still missing.

## The equilibrium side

At $25\unit{^\circ C}$ the reaction entropy is $2(192.8) - 191.6 - 3(130.7) = -198.1\unit{J/(mol\,K)}$: four molecules of gas become two. Then $\Delta_rG^\circ = -91.8 + 298.15(0.1981) = -32.7\unit{kJ/mol}$ and

$$
K = e^{-\Delta_rG^\circ/RT} = 5\times10^{5}
$$

Ammonia is favoured. Because the reaction is exothermic, $K$ falls on heating. Allowing for the change of $\Delta_rH^\circ$ with temperature (it is about $-105\unit{kJ/mol}$ at $400\unit{^\circ C}$), one obtains $K = 1.8\times10^{-4}$ at $400\unit{^\circ C}$ and $4.9\times10^{-5}$ at $450\unit{^\circ C}$. Ten powers of ten have been lost.

How much ammonia does this mean? Start from nitrogen and hydrogen in the ratio $1:3$ and call $y$ the mole fraction of ammonia at equilibrium. The rest, $1-y$, keeps the ratio $1:3$, so the partial pressures are

$$
p_\mathrm{NH_3} = y\,p,\qquad p_\mathrm{N_2} = \tfrac14(1-y)\,p,\qquad p_\mathrm{H_2} = \tfrac34(1-y)\,p
$$

where $p$ is the total pressure. Insert them in the constant, with $p^\circ = 1\unit{bar}$:

$$
K = \frac{(p_\mathrm{NH_3}/p^\circ)^2}{(p_\mathrm{N_2}/p^\circ)(p_\mathrm{H_2}/p^\circ)^3} = \frac{256}{27}\,\frac{y^2}{(1-y)^4}\left(\frac{p^\circ}{p}\right)^{2}
$$

**Limiting case.** If $y$ is small, $(1-y)^4 \approx 1$ and $y \approx 0.325\sqrt K\,p/p^\circ$: the yield grows in proportion to the pressure. At $400\unit{^\circ C}$ and $1\unit{bar}$ this gives $y = 0.44\%$; the full equation gives $0.43\%$. At higher pressure the growth slows down: $25\%$ at $100\unit{bar}$, $36\%$ at $200$, $48\%$ at $400$.

![Left: equilibrium percentage of ammonia from a 1 to 3 mixture, computed for ideal gases; it falls with temperature and rises with pressure. Right: a model of the ammonia formed in a fixed time at 200 bar. Each curve follows the rate at low temperature and the equilibrium at high temperature, so it has a maximum; a better catalyst, 20 times faster, moves it from 570 to 456 °C and raises it from 8 to 22 percent.](../../../figures/inorganic-chemistry/industrial-inorganic-chemistry/ammonia-equilibrium-and-rate.svg)

These numbers treat the gases as ideal. At hundreds of bars the attraction between ammonia molecules lowers their activity, and real mixtures contain somewhat more ammonia than calculated.

## The rate side

The left panel suggests working cold. But at room temperature a mixture of the gases can wait for years. The bond in $\mathrm{N_2}$ has an enthalpy of $946\unit{kJ/mol}$, and no collision at ordinary temperature can break it. A catalyst does not change $K$, as [Le Châtelier's principle](../../general-chemistry/equilibrium-acids-and-bases/le-chateliers-principle.md) already warned, but it opens a path on a surface. On iron, writing $*$ for an empty site, the steps are:

1. $\mathrm{N_2 + 2{*} \rightarrow 2\,N{*}}$ (slow)
2. $\mathrm{H_2 + 2{*} \rightleftharpoons 2\,H{*}}$
3. $\mathrm{N{*} + H{*} \rightleftharpoons NH{*} + {*}}$
4. $\mathrm{NH{*} + H{*} \rightleftharpoons NH_2{*} + {*}}$
5. $\mathrm{NH_2{*} + H{*} \rightleftharpoons NH_3{*} + {*}}$
6. $\mathrm{NH_3{*} \rightleftharpoons NH_3 + {*}}$

The molecule first lies down on the metal, which pushes electrons into its $\pi^*$ orbitals; the bond weakens and breaks while iron-nitrogen bonds form. This **dissociative adsorption** is the slow step. The hydrogenations that follow are fast.

**What the mechanism predicts.** If only step 1 is slow, all the others are at equilibrium, and the nitrogen atoms on the surface are in balance with the gas through $\mathrm{N{*} + \tfrac32 H_2 \rightleftharpoons NH_3 + {*}}$. Let $K_\mathrm N$ be the constant of this balance, and $p$ stand for pressures divided by $p^\circ$. The fractions of sites that are covered by nitrogen and empty, $\theta_\mathrm N$ and $\theta_*$, are related by

$$
\frac{\theta_\mathrm N}{\theta_*} = \frac{p_\mathrm{NH_3}}{K_\mathrm N\,p_\mathrm{H_2}^{3/2}}
$$

If nitrogen atoms are the only abundant species, $\theta_\mathrm N + \theta_* = 1$. Step 1 needs two empty sites, so far from equilibrium the rate, as in the page on [heterogeneous catalysis](../../physical-chemistry/mixtures-and-interfaces/heterogeneous-catalysis.md), is

$$
v = k\,p_\mathrm{N_2}\,\theta_*^2 = \frac{k\,p_\mathrm{N_2}}{\left(1 + \dfrac{p_\mathrm{NH_3}}{K_\mathrm N\,p_\mathrm{H_2}^{3/2}}\right)^{2}}
$$

with $k$ the rate constant. Ammonia *slows its own formation*, not only because the reverse reaction grows, but because it keeps the surface covered with nitrogen. Removing it from the gas helps twice.

## The iron catalyst

The working catalyst is metallic iron, obtained by reducing an iron oxide, with small amounts of other oxides called **promoters**. Alumina and similar oxides keep the tiny iron crystals apart, so that the surface stays large. Potassium compounds give electrons to the metal, which helps to break $\mathrm{N_2}$ and loosens the hold on ammonia.

Iron is a compromise in its turn. Metals further left in the periodic table split nitrogen easily and then hold the atoms too tightly; metals further right hardly split it. Iron and ruthenium lie near the top of the volcano. Ruthenium is more active and far more expensive. Oxygen compounds, such as water and carbon monoxide, and sulfur poison the iron, so the gases must be purified with care.

## The compromise in numbers

The right panel of the figure combines the two sides in a simple model. In a fixed contact time $t$ the mixture approaches equilibrium as $y = y_\mathrm{eq}(1-e^{-k't})$, with an Arrhenius constant $k'$ of activation energy $120\unit{kJ/mol}$ (an assumed value). At low temperature the exponential decides, at high temperature $y_\mathrm{eq}$. In between lies the best temperature, and it depends on the catalyst: the more active the solid, the cooler the reactor and the *better the yield*. A catalyst does not shift the equilibrium, but it allows us to work where the equilibrium is better.

Typical conditions are $400$ to $500\unit{^\circ C}$ and pressures of the order of $200\unit{bar}$. Higher pressure would help both yield and rate, but compressors and thick steel vessels cost money and energy.

**Worked example: one pass and the loop.** Suppose the gas leaves the reactor with $y = 0.15$, below the $0.25$ of equilibrium at $450\unit{^\circ C}$ and $200\unit{bar}$. From $1\unit{mol}$ of $\mathrm{N_2}$ and $3$ of $\mathrm{H_2}$, let $\xi$ moles of nitrogen react. The total amount becomes $4-2\xi$ and

$$
y = \frac{2\xi}{4-2\xi}\quad\Rightarrow\quad \xi = \frac{2y}{1+y} = \frac{0.30}{1.15} = 0.26
$$

Only a quarter of the nitrogen has reacted. The gas is cooled, ammonia condenses under pressure, and the rest returns to the reactor with fresh gas. With the loop nearly all the hydrogen is used in the end, although no single pass comes close to it.

**Heat.** The reaction releases $0.26\times105 = 27\unit{kJ}$, while the $3.5\unit{mol}$ of gas have a heat capacity of about $114\unit{J/K}$. Without cooling the temperature would rise by some $240\unit{K}$ and the equilibrium would collapse. The catalyst is therefore divided into beds with cooling between them, and the heat warms the incoming gas and raises steam.

## Hydrogen, energy and carbon

Most of the energy is not spent on squeezing the gases. It goes into making hydrogen, usually from natural gas and steam. The ideal overall reaction is $\mathrm{CH_4 + 2\,H_2O \rightarrow CO_2 + 4\,H_2}$, so the $1.5$ moles of $\mathrm{H_2}$ needed for one mole of ammonia take $0.375\unit{mol}$ of methane. With a heat of combustion of $803\unit{kJ/mol}$ (water as vapour) this is $301\unit{kJ}$ per mole of ammonia, or

$$
\frac{301\unit{kJ/mol}}{17.03\unit{g/mol}} = 17.7\unit{GJ/t}
$$

and at least $0.375\times44.0/17.03 = 0.97\unit{t}$ of $\mathrm{CO_2}$ per tonne. Real plants need more, because methane is also burnt to supply heat; good ones use somewhat under $30\unit{GJ/t}$. For comparison, ideal compression from $1$ to $200\unit{bar}$ at room temperature takes only $1.5\unit{GJ/t}$. World capacity is above $200$ million tonnes a year, so ammonia is among the largest single sources of $\mathrm{CO_2}$ in the chemical industry. Making the hydrogen by electrolysis with renewable electricity avoids this carbon, at a higher cost in most places today.

## From the reactor to the field

Most synthetic ammonia becomes fertiliser: as urea, $\mathrm{CO(NH_2)_2}$, as ammonium salts, or, after oxidation to nitric acid, as nitrates. A large part of the nitrogen in the proteins of humanity has passed through a Haber-Bosch reactor. The benefit has a price. Much of the nitrogen spread on fields is not taken up by crops, and reaches rivers as nitrate, where it feeds algae, or the air as dinitrogen monoxide, a strong greenhouse gas. The ability to fix nitrogen also freed the manufacture of explosives from imported nitrates in the First World War.

## Common mistakes and limits

- **"The high temperature favours ammonia."** It favours the rate and harms the equilibrium.
- **"The catalyst increases the yield at equilibrium."** It increases what is reached in a given time.
- **Reading $y$ as the conversion.** With $y = 0.15$ the conversion is $0.26$, because the number of molecules falls.
- **Taking the right panel as a design.** A single exponential replaces the real rate law; only its shape is meant to be trusted.

## Connections

The page applies [Le Châtelier's principle](../../general-chemistry/equilibrium-acids-and-bases/le-chateliers-principle.md) and [surface kinetics](../../physical-chemistry/mixtures-and-interfaces/heterogeneous-catalysis.md) to one reaction. The inertness of dinitrogen is explained in the *nitrogen group*. The *contact process* for sulfuric acid faces the same conflict and solves it with little pressure and more stages.
